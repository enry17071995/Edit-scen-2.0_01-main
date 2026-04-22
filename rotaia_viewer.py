#from email import header
import math
import logging
import ctypes
from ctypes import wintypes
import tkinter as tk
from tkinter import ttk
from tkinter import filedialog
from tkinter import messagebox
from typing import Dict, List, Optional
import pandas as pd

from models import BGItem, RMItem, RMCommonHeader
from decoder_service import (decode_bg_header_from_hex,update_bg_header_in_telegram_hex,normalize_bg_user_bits_padding)
import ertms_field
import ertms_message
import Edit_scen_BASE
import Track_to_Train_packets
from packet_length import calculate_l_packet


logger = logging.getLogger(__name__)
if not logger.handlers:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s:%(name)s:%(message)s")


#Definisce una lista di RM  
def get_track_to_train_rm_list():
    return sorted(ertms_message.RADIO_MESSAGE_SCHEMAS.values(),key=lambda cls: cls.nid_message)

def open_new_rm_dialog(parent, on_confirm):
    dialog = tk.Toplevel(parent)
    dialog.title("Nuovo Radio Message")
    dialog.transient(parent)
    dialog.grab_set()
    dialog.resizable(False, False)

    frame = ttk.Frame(dialog, padding=12)
    frame.pack(fill="both", expand=True)

    row = 0

    # -----------------------------
    # Radio direction (fixed)
    # -----------------------------
    ttk.Label(frame, text="Direzione:").grid(row=row, column=0, sticky="w")
    ttk.Label(frame, text="Track to Train").grid(row=row, column=1, sticky="w")
    row += 1

    # -----------------------------
    # Tipo RM
    # -----------------------------
    ttk.Label(frame, text="Radio Message:").grid(row=row, column=0, sticky="w")

    rm_list = get_track_to_train_rm_list()
    rm_map = {
        f"{rm.nid_message} - {rm.name}": rm
        for rm in rm_list
    }

    var_rm = tk.StringVar()
    rm_combo = ttk.Combobox(
        frame,
        textvariable=var_rm,
        values=list(rm_map.keys()),
        state="readonly",
        width=40
    )
    rm_combo.grid(row=row, column=1, sticky="w")

    if rm_map:
        rm_combo.current(0)

    row += 1

    # -----------------------------
    # Versione ETCS (fissa)
    # -----------------------------
    ttk.Label(frame, text="Versione:").grid(row=row, column=0, sticky="w")
    ttk.Label(
        frame,
        text="33 - Version 2.1, introduced in SRS 3.5.0"
    ).grid(row=row, column=1, sticky="w")
    row += 1

    # -----------------------------
    # Pulsanti
    # -----------------------------
    buttons = ttk.Frame(frame)
    buttons.grid(row=row, column=0, columnspan=2, pady=(12, 0), sticky="e")

    def ok():
        key = var_rm.get()
        if key:
            schema = rm_map[key]
            on_confirm(schema)
        dialog.destroy()

    ttk.Button(buttons, text="OK", command=ok).pack(side="right", padx=4)
    ttk.Button(buttons, text="Cancel", command=dialog.destroy).pack(side="right")

def create_rm_header_field(parent, row, field, header):
    ttk.Label(parent, text=f"{field.name}:").grid(row=row, column=0, sticky="w")

    var = tk.StringVar(value=str(header.get(field.name)))

    if field.values:
        combo = ttk.Combobox(
            parent,
            textvariable=var,
            state="readonly",
            values=[f"{k} - {v}" for k, v in field.values.items()],
            width=40
        )
        combo.grid(row=row, column=1, sticky="w")

        def on_select(_=None):
            try:
                key = int(var.get().split(" ")[0])
                header.set(field.name, key)
            except Exception:
                pass

        combo.bind("<<ComboboxSelected>>", on_select)

    else:
        entry = ttk.Entry(parent, textvariable=var, width=20)
        entry.grid(row=row, column=1, sticky="w")

        def on_change(*_):
            try:
                header.set(field.name, int(var.get()))
            except ValueError:
                pass

        var.trace_add("write", on_change)

    ttk.Label(
        parent,
        text=field.description,
        foreground="gray"
    ).grid(row=row, column=2, sticky="w", padx=(10, 0))

    return row + 1


class RotaiaViewer(tk.Tk):
    """
    Viewer grafico di una rotaia con righello metrico e strumenti:
    - Selezione/trascinamento: sposta la vista verso sinistra/destra
    - Misura: misura la distanza tra due punti (click iniziale/finale)
    """
    
    def _get_mouse_monitor_geometry(self):
        """Ritorna (left, top, width, height) del monitor dove si trova il mouse."""
        if not hasattr(ctypes, "windll"):
            return (0, 0, self.winfo_screenwidth(), self.winfo_screenheight())

        class POINT(ctypes.Structure):
            _fields_ = [("x", wintypes.LONG), ("y", wintypes.LONG)]

        class RECT(ctypes.Structure):
            _fields_ = [
                ("left", wintypes.LONG),
                ("top", wintypes.LONG),
                ("right", wintypes.LONG),
                ("bottom", wintypes.LONG),
            ]

        class MONITORINFO(ctypes.Structure):
            _fields_ = [
                ("cbSize", wintypes.DWORD),
                ("rcMonitor", RECT),
                ("rcWork", RECT),
                ("dwFlags", wintypes.DWORD),
            ]

        user32 = ctypes.windll.user32
        pt = POINT()
        if not user32.GetCursorPos(ctypes.byref(pt)):
            return (0, 0, self.winfo_screenwidth(), self.winfo_screenheight())

        MONITOR_DEFAULTTONEAREST = 2
        hmonitor = user32.MonitorFromPoint(pt, MONITOR_DEFAULTTONEAREST)
        if not hmonitor:
            return (0, 0, self.winfo_screenwidth(), self.winfo_screenheight())

        mi = MONITORINFO()
        mi.cbSize = ctypes.sizeof(MONITORINFO)
        if not user32.GetMonitorInfoW(hmonitor, ctypes.byref(mi)):
            return (0, 0, self.winfo_screenwidth(), self.winfo_screenheight())

        work = mi.rcWork
        width = max(300, work.right - work.left)
        height = max(200, work.bottom - work.top)
        return (work.left, work.top, width, height)
    

    def _configure_new_rm(self, rm: RMItem):
            def on_rm_selected(schema):
                rm.schema = schema
                rm.nid_message = schema.nid_message
                rm.version = 33  # Subset-026 v3.6.0
                rm.header.set("NID_MESSAGE", schema.nid_message)
                rm.header.set("M_ACK", 0)

                # ✅ USCITA DAL TOOL RM
                self.active_rm = None
                self.tool = "pan"
                self._update_tool_ui()
                self._redraw_all()

                self._open_rm_editor(rm)
            open_new_rm_dialog(self, on_rm_selected)

    def _rm_from_row(self, row):

        # ✅ tipo oggetto: RM / FSK
        tipo = str(row.get("ente", "")).strip().upper()
        if tipo != "RM":
            return None

        # ✅ ente reale RM: RBC1 / RBC2 / ...
        ente_rm = str(row.get("n_pig boe/rbc msg", "")).strip().upper()
        if not ente_rm or pd.isna(ente_rm):
            return None

        # ✅ progressiva chilometrica
        world_m = row.get("distanza progressiva (m)")
        if pd.isna(world_m):
            return None

        # ✅ telegramma RM
        telegram_hex = (
            row.get("telegramma ertms")
            or row.get("telegramma ertms hex")
            or row.get("telegramma")
            or ""
        )

        if pd.isna(telegram_hex):
            return None

        bits = Edit_scen_BASE.hex_to_bits(str(telegram_hex).strip())
        decoded_packets = []

        decoded = Edit_scen_BASE.decode_radio_message(bits, decoded_packets)
        if not decoded or not decoded.get("schema"):
            return None

        prefix = decoded["prefix"]
        schema = decoded["schema"]

        rm = RMItem(
            world_m=float(world_m),
            ente=ente_rm,          # ✅ RBC1, RBC2, ...
            image=self.RM_insert_icon
        )

        rm.schema = schema
        rm.nid_message = prefix.get("NID_MESSAGE")
        rm.version = 33
        rm.telegram_hex = str(telegram_hex).strip()

        for k, v in prefix.items():
            rm.header.set(k, v)

        rm.packets = decoded_packets
        return rm


    def _bg_from_row(self, row):
        

        ente = row.get("ente", "")
        if pd.isna(ente):
            return None

        ente = str(ente).strip().upper()
        if ente != "FSK":
            return None

        world_m = row.get("distanza progressiva (m)")
        if pd.isna(world_m):
            return None

        telegram_hex = row.get("user bits", "")
        if pd.isna(telegram_hex):
            telegram_hex = ""

        bg = BGItem(
            world_m=float(world_m),
            image=self.BG_insert_icon
        )

        telegram_hex = str(telegram_hex).strip()
        if telegram_hex:
            bg.telegram_hex = telegram_hex
            header = decode_bg_header_from_hex(telegram_hex)
            for k, v in header.items():
                bg.header.set(k, v)


        return bg


    def _autoscale_to_separate_bgs(self):
        """
        Imposta una scala (PIXELS_PER_METER) tale da rendere
        selezionabili BG molto vicini tra loro.
        """
        if len(self.bgs) < 2:
            return

        # distanza minima reale tra BG
        positions = sorted(bg.world_m for bg in self.bgs)
        min_dist = min(b - a for a, b in zip(positions, positions[1:]))

        if min_dist <= 0:
            return

        # stima larghezza icona BG in pixel (dopo subsample)
        ICON_WIDTH_PX = 20   # valore realistico

        # pixel/metri necessari per separare le icone
        required_ppm = ICON_WIDTH_PX / min_dist

        # non scendere sotto la scala "overview" (500 m visibili)
        default_ppm = (self.canvas_w - 80) / 500.0

        self.PIXELS_PER_METER = max(required_ppm, default_ppm)

    def _importa_scenario_da_excel(self):
        path = filedialog.askopenfilename(
            title="Importa scenario da Excel",
            filetypes=(("Excel 97-2003", "*.xls"),)
        )
        if not path:
            return

        try:
            df = pd.read_excel(path)

            # ✅ NORMALIZZAZIONE QUI (df ESISTE SICURAMENTE)
            df.columns = (
                df.columns
                  .str.strip()
                  .str.lower()
            )

        except Exception as e:
            messagebox.showerror(
                "Errore importazione scenario",
                f"Errore lettura Excel:\n{e}"
            )
            return

        # ---- da qui in poi df è sempre valido ----
        self.bgs.clear()
        self.rms.clear()

        for _, row in df.iterrows():
            bg = self._bg_from_row(row)
            if bg:
                self.bgs.append(bg)
                continue

            rm = self._rm_from_row(row)
            if rm:
                self.rms.append(rm)

        if not self.bgs and not self.rms:
            messagebox.showwarning(
                "Importazione scenario",
                "Nessun BG o RM importato"
            )
            return

        all_pos = [o.world_m for o in self.bgs + self.rms]
        self.view_offset_m = max(0, min(all_pos) - 20)
        self.scale.set(int(self.view_offset_m))

        self._autoscale_to_separate_bgs()
        self._redraw_all()

        messagebox.showinfo(
            "Importazione scenario",
            f"BG importati: {len(self.bgs)}\nRM importati: {len(self.rms)}"
        )


    def _salva_scenario(self):
        # Logica per il salvataggio (da implementare)
        logger.info("Salva scenario cliccato")
        messagebox.showinfo("Scenario", "Salvataggio scenario: da implementare")


    def __init__(self):
        super().__init__()
        self.title("Rotaia Viewer")
        self.resizable(True, True)
        self.state("normal")

        # Posiziona la finestra nel monitor dove si trova il mouse.
        mon_x, mon_y, mon_w, mon_h = self._get_mouse_monitor_geometry()
        start_w = min(1280, max(900, mon_w - 120))
        start_h = min(560, max(420, mon_h - 120))
        start_x = mon_x + max(10, (mon_w - start_w) // 2)
        start_y = mon_y + max(10, (mon_h - start_h) // 2)
        self.geometry(f"{start_w}x{start_h}+{start_x}+{start_y}")
        self.maxsize(mon_w, mon_h)
        
        # --- Parametri BG ---
        self.bgs: List[BGItem] = []
        self.active_bg: Optional[BGItem] = None
        self.selected_bg: Optional[BGItem] = None
        self.icons: Dict[str, tk.PhotoImage] = {}
        self.BG_insert_icon = self._load_icon("BG image.png", 25, 25)


        # --- Parametri Radiomessaggi ---
        self.rms: List[RMItem] = []
        self.active_rm: Optional[RMItem] = None 
        self.RM_insert_icon = self._load_icon("RM image.png", 25, 25)
        self.selected_rm: Optional[RMItem] = None


        # --- Parametri visuali ---
        self.canvas_w = start_w
        self.canvas_h = 220
        # Vogliamo che l'etichetta "0" del righello sia allineata al bordo sinistro,
        # quindi senza margine a sinistra per la parte grafica.
        self.pad_left = 40
        self.pad_top = 10


        # ---------------------------------------------
        # Scala di default: ~500 m visibili nel canvas
        # ---------------------------------------------
        self.base_pixels_per_meter = (self.canvas_w - 80) / 500.0
        self.zoom = 1.0
        self.PIXELS_PER_METER = self.base_pixels_per_meter


        # Righello (tacche ogni 5 metri)
        self.RULER_MINOR_STEP_M = 5
        self.RULER_MAJOR_STEP_M = 50
        self.RULER_LABEL_STEP_M = 500

        # Rotaia
        # Sposta un po la rotaia verso l'alto per separarla dal righello
        self.track_y = 60
        self.rail_thickness = 3
        self.sleeper_width = 10
        self.sleeper_height = 6
        # Densita traverse: scelto per combaciare con la scala del righello (in stile screenshot).
        self.sleeper_spacing_m = 100  # distanza tra traverse (metri)
        self.rail_gap_px = 16

        # Riga di disegno righello scollegata dall'asse della rotaia
        # (così la separazione verticale resta costante anche se spostiamo la rotaia).
        self.ruler_top_y = 110

        # --- Stato interazione ---
        self.tool = "pan"  # "pan" | "measure"
        self.drag_start_x = None
        self.view_offset_start = 0.0  # meters
        self.view_offset_m = 0.0  # meters: quanto "scorri" la vista

        self.measure_start_m = None
        self.measure_end_m = None
        self.measure_line_start_id = None
        self.measure_line_end_id = None
        self.measure_text_id = None

        # Testo "distanza dall'origine" vicino al cursore
        self.cursor_dist_text_id = None

        # Slider range (metri) solo positivi
        self.slider_min = 0
        self.slider_max = 15000

        self._build_ui()
        self._redraw_all()
        self.bind("<Delete>", self._delete_selected_bg)

    def _load_icon(self, path: str, subsample_x: int, subsample_y: int) -> tk.PhotoImage:
        key = f"{path}:{subsample_x}:{subsample_y}"
        if key not in self.icons:
            self.icons[key] = tk.PhotoImage(file=path).subsample(subsample_x, subsample_y)
        return self.icons[key]

    def _on_canvas_resize(self, event: tk.Event):
        new_w = max(300, int(event.width))
        new_h = max(140, int(event.height))
        if new_w == self.canvas_w and new_h == self.canvas_h:
            return

        self.canvas_w = new_w
        self.canvas_h = new_h
        if hasattr(self, "scale") and self.scale is not None:
            self.scale.configure(length=max(300, self.canvas_w - 120))
        self._recompute_scale_from_canvas()
        self._redraw_all()

    def _recompute_scale_from_canvas(self):
        # Manteniamo il livello di zoom dell'utente, ma adattando la base
        # alla nuova larghezza utile della finestra.
        self.base_pixels_per_meter = max(0.05, (self.canvas_w - 80) / 500.0)
        self.PIXELS_PER_METER = self.base_pixels_per_meter * self.zoom

    # Funzione per trovare i BG vicino al click del mouse
    def _find_bg_at_x(self, x_px, tolerance_px=16):
        world_m = self._world_m_from_screen_x(x_px)

        for bg in self.bgs:
            bg_x = self._screen_x_from_world(bg.world_m)
            if abs(bg_x - x_px) <= tolerance_px:
                return bg
        return None

    # Funzione per trovare i RM vicino al click del mouse
    def _find_rm_at_x(self, x_px, tolerance_px=16):
        world_m = self._world_m_from_screen_x(x_px)

        for rm in self.rms:
            rm_x = self._screen_x_from_world(rm.world_m)
            if abs(rm_x - x_px) <= tolerance_px:
                return rm
        return None
    
    # Funzione per eliminare i BG 
    def _delete_selected_bg(self, _event=None):
        if self.selected_bg and self.selected_bg in self.bgs:
            self.bgs.remove(self.selected_bg)
            self.selected_bg = None
            self._redraw_all()
        # =========================
        # Funzioni MENU Edit da implementare
        # =========================
    def _edit_undo(self):
        messagebox.showinfo("Edit", "Undo non ancora implementato")

    def _edit_redo(self):
        messagebox.showinfo("Edit", "Redo non ancora implementato")
    def _edit_SoML2(self):
        messagebox.showinfo("Edit", "Redo non ancora implementato")

    def _edit_preferences(self):
        messagebox.showinfo("Edit", "Preferences non ancora implementate")


    def _build_ui(self):

        # --- 1. Piano Superiore: Menu File ---
        menu_bar_frame = ttk.Frame(self)
        menu_bar_frame.pack(side="top", fill="x", padx=5, pady=(2, 0))
        
        # =========================
        # MENU FILE
        # =========================
        self.menu_button = tk.Menubutton(menu_bar_frame, text="File", relief="flat")
        self.file_menu = tk.Menu(self.menu_button, tearoff=0)
        self.menu_button.config(menu=self.file_menu)

        self.file_menu.add_command(label="Leggi scenario", command=self._importa_scenario_da_excel)
        self.file_menu.add_command(label="Salva scenario", command=self._salva_scenario)
        
        # Allineato a sinistra sopra i pulsanti
        self.menu_button.pack(side="left")

        # =========================
        # MENU EDIT 
        # =========================
        self.edit_button = tk.Menubutton(menu_bar_frame, text="Edit", relief="flat")
        self.edit_menu = tk.Menu(self.edit_button, tearoff=0)
        self.edit_button.config(menu=self.edit_menu)

        self.edit_menu.add_command(label="Undo",command=self._edit_undo)
        self.edit_menu.add_command(label="Redo",command=self._edit_redo)
        self.edit_menu.add_command(label="L2 SoM",command=self._edit_SoML2)
        self.edit_menu.add_separator()
        self.edit_menu.add_command(label="Preferences",command=self._edit_preferences)

        self.edit_button.pack(side="left")


        # Toolbar (in alto)
        toolbar = ttk.Frame(self)
        toolbar.pack(side="top", fill="x")

        self.Selector_icon = tk.PhotoImage(file="mouse.png")
        self.Selector_icon = self._load_icon("mouse.png", 25, 25)

        # Pulsante di misura delle distanze (pan)
        self.btn_pan = tk.Button(toolbar,text="Selezione",width=40,image=self.Selector_icon,command=self._set_tool_pan,)
        self.measure_icon = self._load_icon("measure_icon.png", 25, 25)
        self.btn_measure = tk.Button(toolbar,image=self.measure_icon,width=40,command=self._set_tool_measure,)
        self.btn_pan.pack(side="left", padx=4, pady=4)
        self.btn_measure.pack(side="left", padx=4, pady=4)
        #-------------------------------------
        
        # Pulsanti zoom (agiscono sulla scala righello/rotaia)
        self.zoom_out_icon = self._load_icon("zoom_minus.png", 25, 25)
        self.btn_zoom_out = tk.Button(toolbar,width=40,image=self.zoom_out_icon,command=self._zoom_out,)
        self.zoom_in_icon = self._load_icon("zoom_plus.png", 25, 25)
        self.btn_zoom_in = tk.Button(toolbar,image=self.zoom_in_icon,width=40,command=self._zoom_in,)
        self.btn_zoom_out.pack(side="left", padx=4, pady=4)
        self.btn_zoom_in.pack(side="left", padx=4, pady=4)
        #-------------------------------------

        # Pulsante per inserire i BG
        self.BG_insert_icon = self._load_icon("BG image.png", 25, 25)
        self.btn_BG_insert = tk.Button(toolbar,image=self.BG_insert_icon,width=40,command=self._set_tool_bg,)        
        self.btn_BG_insert.pack(side="left", padx=4, pady=4)
        #-------------------------------------      

        # Pulsante per inserire i RM
        self.RM_insert_icon = self._load_icon("RM image.png", 25, 25)
        self.btn_RM_insert = tk.Button(toolbar,image=self.RM_insert_icon,width=40,command=self._set_tool_rm,)        
        self.btn_RM_insert.pack(side="left", padx=4, pady=4)
        #-------------------------------------      

        # Canvas
        self.canvas = tk.Canvas(self, width=self.canvas_w, height=self.canvas_h, bg="white")
        self.canvas.pack(side="top", fill="both", expand=True)
        self.canvas.bind("<Configure>", self._on_canvas_resize)

        self.canvas.bind("<ButtonPress-1>", self._on_mouse_down)
        self.canvas.bind("<B1-Motion>", self._on_mouse_drag)
        self.canvas.bind("<ButtonRelease-1>", self._on_mouse_up)
        self.canvas.bind("<Motion>", self._on_mouse_move)

        # Reset misura (rimuove le righe rosse)
        self.bind("<Escape>", lambda _e: self._clear_measurements())
        self.canvas.bind("<ButtonPress-3>", lambda _e: self._clear_measurements())

        # Slider (panning)
        slider_frame = ttk.Frame(self)
        slider_frame.pack(side="bottom", fill="x")

        self.scale = tk.Scale(
            slider_frame,
            from_=self.slider_min,
            to=self.slider_max,
            orient="horizontal",
            length=max(300, self.canvas_w - 120),
            resolution=1,
            command=self._on_slider,
        )
        self.scale.set(self.view_offset_m)
        self.scale.pack(side="left", padx=10, pady=6)

        # Mostra la distanza della vista dall'origine (offset in metri).
        self.lbl_offset = tk.Label(slider_frame, text=f"{self.view_offset_m:.0f} m", width=10)
        self.lbl_offset.pack(side="left", padx=8)

        # Default cursor
        self._update_tool_ui()

    def _set_tool_pan(self):
        self.tool = "pan"
        self.measure_start_m = None
        self.measure_end_m = None
        self._clear_measure_overlays()
        self._update_tool_ui()

    def _set_tool_measure(self):
        self.tool = "measure"
        self.measure_start_m = None
        self.measure_end_m = None
        self._clear_measure_overlays()
        self._update_tool_ui()

    def _set_tool_bg(self):
        self.tool = "bg_insert"
        self.active_bg = None
        self.canvas.config(cursor="plus")

    def _set_tool_rm(self):
        self.tool = "rm_insert"
        self.active_rm = None
        self.canvas.config(cursor="plus")

    def _update_tool_ui(self):
        # Evidenzia il tool attivo
        if self.tool == "pan":
            self.btn_pan.config(relief="sunken", bg="#e8f0ff")
            self.btn_measure.config(relief="raised", bg="SystemButtonFace")
            self.canvas.config(cursor="fleur")
        else:
            self.btn_pan.config(relief="raised", bg="SystemButtonFace")
            self.btn_measure.config(relief="sunken", bg="#e8f0ff")
            self.canvas.config(cursor="crosshair")

    def _apply_zoom(self, new_zoom: float):
        # Limita lo zoom per evitare risultati inutilizzabili
        self.zoom = max(0.5, min(3.0, new_zoom))
        self.PIXELS_PER_METER = self.base_pixels_per_meter * self.zoom
        self._redraw_all()

    def _zoom_in(self):
        self._apply_zoom(self.zoom * 1.2)

    def _zoom_out(self):
        self._apply_zoom(self.zoom / 1.2)

    def _on_slider(self, _value):
        # Scale -> vista: sposta tutto (rotaia + righello)
        try:
            self.view_offset_m = float(self.scale.get())
        except ValueError:
            return
        if self.lbl_offset is not None:
            self.lbl_offset.config(text=f"{self.view_offset_m:.0f} m")
        self._redraw_all()

    def _screen_x_from_world(self, world_m: float) -> float:
        return self.pad_left + (world_m - self.view_offset_m) * self.PIXELS_PER_METER

    def _world_m_from_screen_x(self, screen_x: float) -> float:
        return self.view_offset_m + (screen_x - self.pad_left) / self.PIXELS_PER_METER

    def _on_mouse_down(self, event: tk.Event):
    
        # ------------------------------------------------
        # Click su BG → apre editor BG
        # ------------------------------------------------
        bg = self._find_bg_at_x(event.x)
        if bg:
            self.selected_bg = bg
            self.selected_rm = None
            self._open_bg_editor(bg)
            self._redraw_all()
            return
    
        # ------------------------------------------------
        # Click su RM (solo in modalità pan / mouse)
        # ------------------------------------------------
        if self.tool == "pan":
            rm = self._find_rm_at_x(event.x)
            if rm:
                self.selected_rm = rm
                self.selected_bg = None
                self._open_rm_editor(rm)
                self._redraw_all()
                return
    
            # Pan normale
            self.drag_start_x = event.x
            self.view_offset_start = self.view_offset_m
            return
    
        # ------------------------------------------------
        # Inserimento BG
        # ------------------------------------------------
        if self.tool == "bg_insert":
            world_m = self._world_m_from_screen_x(event.x)
    
            self.active_bg = BGItem(
                world_m=world_m,
                image=self.BG_insert_icon,
                width_m=1.2,
                header={
                    "Q_UPDOWN": 0,
                    "M_VERSION": 0,
                    "Q_MEDIA": 0,
                    "NID_C": 0,
                    "NID_BG": 0,
                },
            )

            #inizializzo il pacchetto 255
            self.active_bg.packets = [{
                "nid_packet": 255,
                "schema": Track_to_Train_packets.Packet255_EndOfInformation,
                "header": {},
                "body": {},
            }]

    
            self.bgs.append(self.active_bg)
            self._redraw_all()
            return
    
        # ------------------------------------------------
        # Inserimento RM
        # ------------------------------------------------
        if self.tool == "rm_insert":
            world_m = self._world_m_from_screen_x(event.x)

            # 1️⃣ CREA L'RM
            rm = RMItem(
                world_m=world_m,
                image=self.RM_insert_icon
            )

            # 2️⃣ REGISTRALO
            self.rms.append(rm)
            self.active_rm = rm
            self._redraw_all()

            # 3️⃣ APRI LA FINESTRA DI SELEZIONE RM
            self._configure_new_rm(rm)

            return

        # ------------------------------------------------
        # Misura
        # ------------------------------------------------
        if self.tool == "measure":
            m = self._world_m_from_screen_x(event.x)
            if self.measure_start_m is None or self.measure_end_m is not None:
                self.measure_start_m = m
                self.measure_end_m = None
                self._clear_measure_overlays(keep_start=True)
                self._draw_measure_start(event.x)
            else:
                self.measure_end_m = m
                self._draw_measure_end(event.x)
                self._draw_measure_text()
    
            self._redraw_all(measure_only=True)


    def _on_mouse_drag(self, event: tk.Event):
        if self.tool == "bg_insert" and self.active_bg is not None:
            world_m = self._world_m_from_screen_x(event.x)
            self.active_bg.world_m = max(0.0, world_m)
            self._redraw_all()
            return
        if self.tool == "rm_insert" and self.active_rm is not None:
            world_m = self._world_m_from_screen_x(event.x)
            self.active_rm.world_m = max(0.0, world_m)
            self._redraw_all()
            return
        if self.tool != "pan":
            return
        if self.drag_start_x is None:
            return

        dx_px = event.x - self.drag_start_x
        dx_m = dx_px / self.PIXELS_PER_METER
        # Trascinando a destra -> vista va a destra -> offset diminuisce
        self.view_offset_m = self.view_offset_start - dx_m

        # Aggiorna slider (clamp nella range)
        self.view_offset_m = max(self.slider_min, min(self.slider_max, self.view_offset_m))
        self.scale.set(int(round(self.view_offset_m)))
        if self.lbl_offset is not None:
            self.lbl_offset.config(text=f"{self.view_offset_m:.0f} m")
        self._redraw_all()
# ---------------------------------------
# Gestione editor BG
# ---------------------------------------
    def _open_bg_editor(self, bg):
        editor = tk.Toplevel(self)
        editor.title("Proprietà BG")
        editor.transient(self)
        editor.focus_set()
        editor.lift()
        self.attributes("-disabled", True)
        self._rebuilding_packet_editor = False

    
        def _on_close_bg_editor():
            self.attributes("-disabled", False)
            editor.destroy()
        editor.protocol("WM_DELETE_WINDOW", _on_close_bg_editor)

        # ----- FRAME CONTENUTO -----
        content = ttk.Frame(editor, padding=12)
        content.pack(fill="both", expand=True)      
        FIELD_WIDTH = 42  # ← una sola misura per tutte le entry, così sono allineate
        INFO_PADX = (10, 0)  # sinistra, destra (rientro delle scritte informative)
        content.columnconfigure(0, weight=0)  # label
        content.columnconfigure(1, weight=1)  # valore (si espande)
        content.columnconfigure(2, weight=0)  # descrizione (fissa)


        row = 0

        # -----------------------------
        # Variabili base
        # -----------------------------

        var_nid_lrbg = tk.IntVar(value=0)   # <-- QUI
        var_nid_bg_ui = tk.IntVar(value=bg.header.get("NID_BG") or 0)
        var_m = tk.DoubleVar(value=bg.world_m)
        telegram_hex = getattr(bg, "telegram_hex", "")

        # -----------------------------
        # NID LRBG
        # -----------------------------

        ttk.Label(content, text="NID_LRBG:").grid(row=row, column=0, sticky="w")
        nid_lrbg_entry = ttk.Entry(content,textvariable=var_nid_lrbg,state="readonly",width=FIELD_WIDTH)
        nid_lrbg_entry.grid(row=row, column=1, sticky="ew")
        ttk.Label(content,text="Derived from NID_C and NID_BG (Subset‑026)",foreground="gray",).grid(row=row, column=2, sticky="w", padx=INFO_PADX)

        row += 1

        # -----------------------------
        # Progressiva chilometrica
        # -----------------------------
        ttk.Label(content, text="Progressiva chilometrica BG (m):").grid(row=row, column=0, sticky="w", pady=6)
        ttk.Entry(content, textvariable=var_m, width=20).grid(row=row, column=1, sticky="w")
        row += 1

        # -----------------------------
        # Telegramma HEX (Text multilinea)
        # -----------------------------
        ttk.Label(content, text="User Bits BG (payload):").grid(row=row, column=0, sticky="nw", pady=(12, 2))
        txt_hex = tk.Text(content, height=4, width=FIELD_WIDTH)
        txt_hex.grid(row=row, column=1, sticky="ew")
        txt_hex.insert("1.0", telegram_hex)
        row += 1

        def get_hex_text() -> str:
            return txt_hex.get("1.0", "end").strip()

        def build_header_payload() -> Dict[str, int]:
            return {k: v.get() for k, v in header_vars.items()}

        def refresh_telegram_from_header():
            try:
                updated_hex = update_bg_header_in_telegram_hex(
                    get_hex_text(),
                    build_header_payload(),
                )

                # ✅ aggiunta padding finale BG
                updated_hex = normalize_bg_user_bits_padding(updated_hex)

            except Exception as e:
                messagebox.showerror("Errore aggiornamento BG", str(e))
                return

            txt_hex.delete("1.0", "end")
            txt_hex.insert("1.0", updated_hex)

        
        def create_header_field_ui(parent, row, field, header_vars):
            
            def value_label(info):
                if isinstance(info, dict):
                    return info.get("label", "")
                return str(info)

            ttk.Label(parent, text=f"{field.name}:").grid(
                row=row, column=0, sticky="w"
            )

            # valore iniziale
            initial_value = bg.header.get(field.name) or 0
            var = tk.IntVar(value=initial_value)
            header_vars[field.name] = var

            # ==================================================
            # CASO 1: VALORI ENUMERATI → COMBOBOX
            # ==================================================

            if field.values:
                combo = ttk.Combobox(
                    parent,
                    width=FIELD_WIDTH,
                    state="readonly",
                    values=[
                        f"{k} - {value_label(info)}"
                        for k, info in field.values.items()
                        if not isinstance(info, dict) or info.get("valid", True)
                    ]
                )
                combo.grid(row=row, column=1, sticky="ew")

                def sync_combo():
                        v = var.get()
                        info = field.values.get(v)
                        if info is not None:
                            combo.set(f"{v} - {value_label(info)}")

                def sync_var(_event=None):
                    value = int(combo.get().split(" ")[0])
                    var.set(value)
                sync_combo()
                combo.bind("<<ComboboxSelected>>", sync_var)

                ttk.Label(parent,text=field.description,foreground="black").grid(row=row, column=2, sticky="w", padx=INFO_PADX)

            # ==================================================
            # CASO 2: VALORE NUMERICO (range + special values)
            # ==================================================
            else:
                entry = ttk.Entry(parent, textvariable=var, width=FIELD_WIDTH)
                entry.grid(row=row, column=1, sticky="ew")
                info_label = ttk.Label(parent, text=field.description, foreground="black")
                info_label.grid(row=row, column=2, sticky="w", padx=INFO_PADX)

                def validate_numeric(*_):
                    try:
                        value = var.get()
                    except tk.TclError:
                        entry.configure(foreground="red")
                        info_label.configure(
                            text="Invalid numeric value",
                            foreground="red"
                        )
                        return
                    # --------------------------
                    # SPECIAL VALUES (es. 254/255)
                    # --------------------------
                    if field.special_values and value in field.special_values:
                        entry.configure(foreground="#0040ff")  # blu
                        info_label.configure(
                            text=field.special_values[value],
                            foreground="#0040ff"
                        )
                        return

                    # --------------------------
                    # RANGE NORMALE
                    # --------------------------
                    if (
                        field.min_value is not None
                        and field.max_value is not None
                        and field.min_value <= value <= field.max_value
                    ):
                        entry.configure(foreground="black")
                        info_label.configure(
                            text=field.description,
                            foreground="black"
                        )
                        return

                    # --------------------------
                    # FUORI SCALA
                    # --------------------------
                    entry.configure(foreground="red")
                    if field.min_value is not None and field.max_value is not None:
                        info_label.configure(
                            text=f"Value out of range ({field.min_value}–{field.max_value} or special)",
                            foreground="red"
                        )
                    else:
                        info_label.configure(
                            text="Value out of range",
                            foreground="red"
                        )
                var.trace_add("write", validate_numeric)
                validate_numeric()
            return row + 1

        # -----------------------------
        # Header BG
        # -----------------------------
        ttk.Label(content,text="Header BG",font=("Segoe UI", 9, "bold")).grid(row=row, column=0, columnspan=2, sticky="w", pady=(16, 6))
        row += 1
        header_vars = {}
    
        for field in ertms_field.TELEGRAM_HEADER_FIELDS:
            row = create_header_field_ui(content, row, field, header_vars)
        
            if telegram_hex:
                try:
                    decoded_header = decode_bg_header_from_hex(telegram_hex)
                    for name, value in decoded_header.items():
                        if name in header_vars:
                            header_vars[name].set(value)
                except Exception as e:
                    logger.warning("Decodifica automatica telegramma BG fallita: %s", e)


        #Aggiornamento NID_LRBG (calcolato da NID_C e NID_BG)
        def update_nid_lrbg(*_):
            nid_c_var = header_vars.get("NID_C")
            nid_bg_var = header_vars.get("NID_BG")
            if not nid_c_var or not nid_bg_var:
                return
            try:
                # ✅ leggi i valori come stringa
                nid_c_str = nid_c_var.get()
                nid_bg_str = nid_bg_var.get()
                # ✅ se uno dei due campi è vuoto, fermati
                if nid_c_str in ("", None) or nid_bg_str in ("", None):
                    var_nid_lrbg.set(0)
                    return
                # ✅ conversione sicura
                nid_c = int(nid_c_str)
                nid_bg = int(nid_bg_str)
            except (ValueError, tk.TclError):
                # ✅ valore intermedio non valido (digitazione in corso)
                var_nid_lrbg.set(0)
                return
            # ✅ caso speciale Subset-026
            if nid_bg == 16383:
                var_nid_lrbg.set(16777215)
                return
            # ✅ check range
            if not (0 <= nid_c <= 1023 and 0 <= nid_bg <= 16382):
                var_nid_lrbg.set(0)
                return
            # ✅ calcolo finale corretto
            var_nid_lrbg.set((nid_c << 14) | nid_bg)

        # bind SOLO se esistono
        header_vars["NID_C"].trace_add("write", update_nid_lrbg)
        header_vars["NID_BG"].trace_add("write", update_nid_lrbg)
        update_nid_lrbg()

        # -----------------------------
        # Decodifica Header
        # -----------------------------

        def decode_telegram():
            try:
                header = decode_bg_header_from_hex(get_hex_text())
            except Exception as e:
                messagebox.showerror("Errore decodifica", str(e))
                return

            for name, value in header.items():
                if name in header_vars:
                    header_vars[name].set(value)

        def apply():
            nid_c = header_vars["NID_C"].get()
            nid_bg = header_vars["NID_BG"].get()
            mcount = header_vars["M_MCOUNT"].get()

            if not (0 <= nid_c <= 1023):
                messagebox.showerror(
                    "Valore non valido",
                    "NID_C deve essere compreso tra 0 e 1023"
                )
                return

            if not (0 <= mcount <= 255):
                messagebox.showerror(
                    "Valore non valido",
                    "M_MCOUNT deve essere compreso tra 0 e 255"
                )
                return

            if not (0 <= nid_bg <= 16383):
                messagebox.showerror(
                    "Valore non valido",
                    "NID_BG deve essere compreso tra 0 e 16383"
                )
                return

            bg.world_m = max(0.0, var_m.get())

            # ✅ AGGIUNTA: normalizza il padding finale BG
            padded_hex = normalize_bg_user_bits_padding(get_hex_text())

            # ✅ AGGIUNTA: salva il telegramma padded nel modello
            bg.telegram_hex = padded_hex

            # ✅ AGGIUNTA: aggiorna la TextBox per coerenza visiva
            txt_hex.delete("1.0", "end")
            txt_hex.insert("1.0", padded_hex)

            for field_name, var in header_vars.items():
                bg.header.set(field_name, var.get())

            self._redraw_all()
            self.attributes("-disabled", False)
            editor.destroy()


        # =============================
        # Pacchetti BG (UI)
        # =============================
        
        def bg_packet_label(packet):
            schema = packet.get("schema")
            if not schema:
                return "Unknown packet"
            return f"Packet {packet['nid_packet']} – {schema.name}"

        ttk.Label(content, text="Pacchetti BG", font=("Segoe UI", 9, "bold")).grid(row=row, column=0, sticky="w", pady=(16, 6))
        row += 1
        # Finestre pacchetti e variabili dei pacchetti
        packets_frame = ttk.Frame(content)
        packets_frame.grid(row=row, column=1, sticky="nsew")
        packets_frame.columnconfigure(0, weight=0)  # lista pacchetti
        packets_frame.columnconfigure(1, weight=1)  # dettaglio pacchetto
        row += 1
        
        packets_listbox = tk.Listbox(packets_frame, height=8, width=40)
        packets_listbox.grid(row=0, column=0, sticky="ns")
        scroll = ttk.Scrollbar(packets_frame, orient="vertical", command=packets_listbox.yview)
        scroll.grid(row=0, column=0, sticky="nse", padx=(0, 4))
        packets_listbox.config(yscrollcommand=scroll.set)


        # ==============================
        # Editor pacchetto scrollabile
        # ==============================

        editor_canvas = tk.Canvas(packets_frame, highlightthickness=0)
        editor_canvas.grid(row=0, column=1, sticky="nsew", padx=(12, 0))

        editor_scroll = ttk.Scrollbar(packets_frame,orient="vertical",command=editor_canvas.yview)
        editor_scroll.grid(row=0, column=2, sticky="ns")
        editor_canvas.configure(yscrollcommand=editor_scroll.set)
        packet_editor_frame = ttk.Frame(editor_canvas)

        # Inserisce il frame nel canvas
        editor_canvas.create_window(
            (0, 0),
            window=packet_editor_frame,
            anchor="nw"
        )
        # Aggiorna l'area scrollabile quando cambia il contenuto
        def _update_editor_scrollregion(event=None):
            editor_canvas.configure(
                scrollregion=editor_canvas.bbox("all")
            )
        packet_editor_frame.bind("<Configure>", _update_editor_scrollregion)
        
        def _is_descendant(widget, ancestor):
            """Ritorna True se widget è ancestor o figlio (ricorsivo)"""
            while widget is not None:
                if widget == ancestor:
                    return True
                widget = widget.master
            return False

        # Permette lo scroll con la rotella del mouse
        def _on_mousewheel(event):
            # trova il widget reale sotto il mouse
            widget = editor.winfo_containing(event.x_root, event.y_root)

            # scroll SOLO se il mouse è sopra il canvas / frame editor
            if widget and _is_descendant(widget, editor_canvas):
                editor_canvas.yview_scroll(int(-event.delta / 120), "units")
                return "break"

            # altrimenti lascia passare (combobox, entry, ecc.)

        def _on_linux_scroll(event):
            widget = editor.winfo_containing(event.x_root, event.y_root)

            if widget and _is_descendant(widget, editor_canvas):
                if event.num == 4:
                    editor_canvas.yview_scroll(-1, "units")
                elif event.num == 5:
                    editor_canvas.yview_scroll(1, "units")
                return "break"
        
        editor.bind("<MouseWheel>", _on_mousewheel)
        editor.bind("<Button-4>", _on_linux_scroll)
        editor.bind("<Button-5>", _on_linux_scroll)


        #Funzione per svuotare il pannello. 
        # Serve ogni volta che cambia selezione.
        def clear_packet_editor():
            for w in packet_editor_frame.winfo_children():
                w.destroy()
        
        def is_field_visible(field, context_data, conditional_fields):
            for ctrl_name, dependent_fields in conditional_fields.items():
                if field.name in [f.name for f in dependent_fields]:
                    return context_data.get(ctrl_name, 0) == 1
            return True
        def render_loop_block(packet, loop_def, start_row):
            row = start_row
            body = packet["body"]

            raw_count = body.get(loop_def["count_field"], 0)
            offset = loop_def.get("offset", 0)
            count = raw_count + offset
            if count < 0:
                count = 0
            loops_storage = body.setdefault("__loops__", {})
            loop_rows = loops_storage.setdefault(loop_def["count_field"], [])

            while len(loop_rows) < count:
                loop_rows.append({})
            while len(loop_rows) > count:
                loop_rows.pop()

            fields = loop_def.get("fields", [])
            conditional_fields = loop_def.get("conditional_fields", {})

            for idx, loop_data in enumerate(loop_rows):
                ttk.Label(
                    packet_editor_frame,
                    text=f"Loop {idx + 1}",
                    font=("Segoe UI", 9, "bold")
                ).grid(row=row, column=0, sticky="w", pady=(8, 4))
                row += 1

                for field in fields:
                
                    if not is_field_visible(field, loop_data, conditional_fields):
                        continue
                    
                    ttk.Label(packet_editor_frame, text=field.name).grid(row=row, column=0, sticky="w")

                    value = loop_data.get(field.name, 0)
                    var = tk.StringVar(value=str(value))

                    if field.values:
                        combo = ttk.Combobox(
                            packet_editor_frame,
                            state="readonly",
                            width=28,
                            values=[f"{k} - {v}" for k, v in field.values.items()],
                            textvariable=var
                        )
                        combo.grid(row=row, column=1, sticky="w")

                        if value in field.values:
                            var.set(f"{value} - {field.values[value]}")

                        def on_select(_e, f=field, v=var, data=loop_data, pkt=packet):
                            try:
                                data[f.name] = int(v.get().split(" ")[0])
                            except Exception:
                                return
                            if f.name.startswith("Q_"):
                                editor.after_idle(lambda: build_packet_editor(pkt))

                        combo.bind("<<ComboboxSelected>>", on_select)

                    else:
                        entry = ttk.Entry(packet_editor_frame, textvariable=var, width=30)
                        entry.grid(row=row, column=1, sticky="w")

                        def on_change(*_, f=field, v=var, data=loop_data):
                            try:
                                data[f.name] = int(v.get())
                            except ValueError:
                                pass
                            
                        var.trace_add("write", on_change)

                    ttk.Label(
                        packet_editor_frame,
                        text=field.description,
                        foreground="gray",
                        wraplength=280
                    ).grid(row=row, column=2, sticky="w", padx=(8, 0))

                    row += 1

            return row
        
        def render_conditional_block(
            parent,
            data: dict,
            fields: list,
            conditional_blocks: list,
            start_row: int,
            title: Optional[str] = None,
        ):
            row = start_row

            # -----------------------------
            # Titolo del blocco (opzionale)
            # -----------------------------
            if title:
                ttk.Label(
                    parent,
                    text=title,
                    font=("Segoe UI", 9, "bold")
                ).grid(row=row, column=0, sticky="w", pady=(12, 6))
                row += 1

            # -----------------------------
            # Campi base
            # -----------------------------
            for field in fields:
                ttk.Label(parent, text=field.name).grid(row=row, column=0, sticky="w")

                value = data.get(field.name, 0)
                var = tk.StringVar(value=str(value))

                # ENUM
                if field.values:
                    combo = ttk.Combobox(
                        parent,
                        state="readonly",
                        width=28,
                        values=[f"{k} - {v}" for k, v in field.values.items()],
                        textvariable=var,
                    )
                    combo.grid(row=row, column=1, sticky="w")

                    if value in field.values:
                        var.set(f"{value} - {field.values[value]}")

                    def on_select(_e, f=field, v=var, d=data):
                        try:
                            d[f.name] = int(v.get().split(" ")[0])
                        except Exception:
                            return

                    combo.bind("<<ComboboxSelected>>", on_select)

                # NUMERICO
                else:
                    entry = ttk.Entry(parent, textvariable=var, width=30)
                    entry.grid(row=row, column=1, sticky="w")

                    def on_change(*_, f=field, v=var, d=data):
                        try:
                            d[f.name] = int(v.get())
                        except ValueError:
                            pass
                        
                    var.trace_add("write", on_change)

                ttk.Label(
                    parent,
                    text=field.description,
                    foreground="gray",
                    wraplength=280
                ).grid(row=row, column=2, sticky="w", padx=(8, 0))

                row += 1

                # -----------------------------
                # Campi condizionali
                # -----------------------------
                for block in conditional_blocks:
                    cond = block.get("if")

                    show = False

                    # Caso sempre visibile
                    if cond == "always":
                        show = True

                    # Caso condizione strutturata
                    elif isinstance(cond, dict):
                        field_name = cond.get("field")
                        expected_values = cond.get("equals", [])
                        value = data.get(field_name)
                        if value is None:
                            show = False
                        else:
                            show = value in expected_values
                    if show:
                        for cfield in block.get("fields", []):
                            ttk.Label(parent, text=cfield.name).grid(
                                row=row, column=0, sticky="w"
                            )

                            cvar = tk.StringVar(
                                value=str(data.get(cfield.name, 0))
                            )
                            centry = ttk.Entry(
                                parent,
                                textvariable=cvar,
                                width=30
                            )
                            centry.grid(row=row, column=1, sticky="w")

                            def on_cchange(*_, f=cfield, v=cvar, d=data):
                                try:
                                    d[f.name] = int(v.get())
                                except ValueError:
                                    pass
                                
                            cvar.trace_add("write", on_cchange)

                            ttk.Label(
                                parent,
                                text=cfield.description,
                                foreground="gray",
                                wraplength=280
                            ).grid(row=row, column=2, sticky="w", padx=(8, 0))

                            row += 1

            return row


        def render_tail_block(packet, schema, start_row):
            return render_conditional_block(
                parent=packet_editor_frame,
                data=packet["body"],
                fields=getattr(schema, "tail_fields", []),
                conditional_blocks=getattr(schema, "conditional_blocks", []),
                start_row=start_row,
                title="End of Authority",
            )


        def render_packet_loops(packet, schema, start_row):
            row = start_row
            for loop_def in getattr(schema, "loops", []):
                row = render_loop_block(packet, loop_def, row)
            return row

        def render_tail_fields(packet, schema, start_row):
            if not getattr(schema, "tail_fields", None):
                return start_row
            return render_tail_block(packet, schema, start_row)


        def get_packet_field_value(packet, field):
            # Header ETCS del pacchetto
            if field.name in packet.get("header", {}):
                return packet["header"].get(field.name, 0)
            # Body del pacchetto
            return packet["body"].get(field.name, 0)


        def set_packet_field_value(packet, field, value):
            if field.name in packet.get("header", {}):
                packet["header"][field.name] = value
            else:
                packet["body"][field.name] = value

        def resolve_field_and_key(field_def):
            """
            Restituisce:
              field  → oggetto ertms_field
              key    → chiave da usare in packet["body"]
            """
            if isinstance(field_def, dict):
                return field_def["field"], field_def["key"]
            return field_def, field_def.name

        def build_packet_editor(packet):

            if self._rebuilding_packet_editor:
                return
            self._rebuilding_packet_editor = True

            try:
                clear_packet_editor()

                schema = packet["schema"]
                body = packet["body"]

                # ==========================
                # ✅ CALCOLO L_PACKET PRIMA DEL RENDERING
                # ==========================
                try:
                    l_packet = calculate_l_packet(packet)
                    packet.setdefault("header", {})["L_PACKET"] = l_packet
                except Exception as e:
                    logger.warning("Errore calcolo L_PACKET: %s", e)
                # ORA la UI può leggerlo ✅

                ttk.Label(packet_editor_frame,text=f"Packet {packet['nid_packet']} – {schema.name}",
                          font=("Segoe UI", 9, "bold")).grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 6))
                row_pe = 1

                # ==========================
                # 0️⃣ PACKET HEADER ETCS
                # ==========================
                for field in getattr(schema, "packet_header_fields", []):
                    if field.name == "NID_PACKET":
                        continue  # già noto / implicito
                    
                    ttk.Label(packet_editor_frame, text=field.name).grid(
                        row=row_pe, column=0, sticky="w"
                    )
                    value = get_packet_field_value(packet, field)
                    var = tk.StringVar()
                    # ENUM
                    if field.values:
                        values = [f"{k} - {v}" for k, v in field.values.items()]
                        combo = ttk.Combobox(
                            packet_editor_frame,
                            state="readonly",
                            width=28,
                            values=values,
                            textvariable=var
                        )
                        combo.grid(row=row_pe, column=1, sticky="w")
                        if value in field.values:
                            var.set(f"{value} - {field.values[value]}")
                        else:
                            var.set(values[0])
                            set_packet_field_value(packet, field, int(values[0].split(" ")[0]))
                        def on_select(_e, f=field, v=var, pkt=packet):
                            try:
                                set_packet_field_value(pkt, f, int(v.get().split(" ")[0]))
                            except Exception:
                                return
                            editor.after_idle(lambda: build_packet_editor(pkt))
                        combo.bind("<<ComboboxSelected>>", on_select)
                    # NUMERICO
                    else:
                        var.set(str(value))

                        # ✅ L_PACKET NON editabile

                        if field.name == "L_PACKET":
                            ttk.Label(packet_editor_frame,text=str(value),foreground="#1f4cff",
                                font=("Segoe UI", 9, "bold")).grid(row=row_pe, column=1, sticky="w")


                        # altri campi numerici normali
                        else:
                            entry = ttk.Entry(packet_editor_frame, textvariable=var, width=30)
                            entry.grid(row=row_pe, column=1, sticky="w")

                            def on_change(*_, f=field, v=var, pkt=packet):
                                try:
                                    set_packet_field_value(pkt, f, int(v.get()))
                                except ValueError:
                                    pass
                            var.trace_add("write", on_change)

                    ttk.Label(packet_editor_frame,text=field.description,
                        foreground="gray",wraplength=280).grid(row=row_pe, column=2, sticky="w", padx=(8, 0))
                    row_pe += 1

                # ==========================
                # 1️⃣ CAMPI BASE DEL PACCHETTO
                # ==========================

                conditional = getattr(schema, "conditional_fields", {})

                for field_def in getattr(schema, "fields", []):
                    field, key = resolve_field_and_key(field_def)

                    ttk.Label(packet_editor_frame, text=field.name).grid(
                        row=row_pe, column=0, sticky="w"
                    )

                    value = packet["body"].get(key, 0)
                    var = tk.StringVar(value=str(value))

                    entry = ttk.Entry(
                        packet_editor_frame,
                        textvariable=var,
                        width=30
                    )
                    entry.grid(row=row_pe, column=1, sticky="w")

                    def on_change(*_, k=key, v=var, pkt=packet):
                        try:
                            pkt["body"][k] = int(v.get())
                            editor.after_idle(lambda: build_packet_editor(pkt))
                        except ValueError:
                            pass
                        
                    var.trace_add("write", on_change)

                    ttk.Label(
                        packet_editor_frame,
                        text=field.description,
                        foreground="gray",
                        wraplength=280
                    ).grid(row=row_pe, column=2, sticky="w", padx=(8, 0))

                    row_pe += 1
                
                # ==========================
                # ✅ AGGIORNAMENTO AUTOMATICO L_PACKET
                # ==========================
                try:
                    l_packet = calculate_l_packet(packet)
                    packet.setdefault("header", {})["L_PACKET"] = l_packet
                except Exception as e:
                    logger.warning("Errore calcolo L_PACKET: %s", e)

                # ==========================
                # ✅ PRE-LOOP BLOCKS (generic)
                # ==========================
                for block in getattr(schema, "pre_loop_blocks", []):
                    cond = block.get("if")
                    show = True

                    # Condizione strutturata (es. N_ITER >= 1)
                    if isinstance(cond, dict):
                        field = cond.get("field")
                        if "gte" in cond:
                            show = packet["body"].get(field, 0) >= cond["gte"]
                        elif "equals" in cond:
                            show = packet["body"].get(field) in cond["equals"]

                    if show:
                        row_pe = render_conditional_block(
                            parent=packet_editor_frame,
                            data=packet["body"],
                            fields=block.get("fields", []),
                            conditional_blocks=block.get("conditional_blocks", []),
                            start_row=row_pe,
                            title=block.get("title"),
                        )

                # ==========================
                # 2️⃣ LOOP (N_ITER, ecc.)
                # ==========================
                if getattr(schema, "loops", None):
                    row_pe = render_packet_loops(packet, schema, row_pe)

                # ==========================
                # 3️⃣ TAIL FIELDS (Packet 12)
                # ==========================
                row_pe = render_tail_fields(packet, schema, row_pe)

            finally:
                # ✅ SBLOCCA SEMPRE
                self._rebuilding_packet_editor = False

        def on_packet_selected(_event=None):
            sel = packets_listbox.curselection()
            if not sel:
                clear_packet_editor()
                return
            packet = bg.packets[sel[0]]
            build_packet_editor(packet)

        packets_listbox.bind("<<ListboxSelect>>", on_packet_selected)


        def refresh_packets_list():
            packets_listbox.delete(0, tk.END)
            for pkt in bg.packets:
                packets_listbox.insert(tk.END, bg_packet_label(pkt))

        def add_packet():
            win = tk.Toplevel(editor)
            win.title("Aggiungi pacchetto BG")
            win.transient(editor)
            win.grab_set()

            ttk.Label(win, text="Seleziona pacchetto:").pack(padx=12, pady=(12, 4))

            packet_classes = [
                p for p in Track_to_Train_packets.PACKET_SCHEMAS.values()
                if "BG" in getattr(p, "allowed_contexts", {"BG", "RBC","RIU","LOOP"})
            ]

            combo = ttk.Combobox(
                win,
                state="readonly",
                width=50,
                values=[f"{p.nid_packet} - {p.name}" for p in packet_classes]
            )
            combo.pack(padx=12)
            combo.current(0)

            def ok():
                cls = packet_classes[combo.current()]
                new_packet = {
                    "nid_packet": cls.nid_packet,
                    "schema": cls,
                    "header": {},
                    "body": {},
                }
                # ✅ se esiste il Packet 255, inserisci PRIMA di lui
                idx_255 = next(
                    (i for i, pkt in enumerate(bg.packets) if pkt.get("nid_packet") == 255),
                    None
                )
                if idx_255 is None:
                    bg.packets.append(new_packet)
                else:
                    bg.packets.insert(idx_255, new_packet)
                refresh_packets_list()
                win.destroy()

            ttk.Button(win, text="OK", command=ok).pack(pady=12)
            
        def remove_packet():
            sel = packets_listbox.curselection()
            if not sel:
                return
            del bg.packets[sel[0]]
            refresh_packets_list()
                
        def move_packet_up():
            sel = packets_listbox.curselection()
            if not sel or sel[0] == 0:
                return
            i = sel[0]
            bg.packets[i-1], bg.packets[i] = bg.packets[i], bg.packets[i-1]
            refresh_packets_list()
            packets_listbox.selection_set(i-1)

        def move_packet_down():
            sel = packets_listbox.curselection()
            if not sel or sel[0] >= len(bg.packets) - 1:
                return
            i = sel[0]
            bg.packets[i+1], bg.packets[i] = bg.packets[i], bg.packets[i+1]
            refresh_packets_list()
            packets_listbox.selection_set(i+1)

        pkt_btns = ttk.Frame(content)
        pkt_btns.grid(row=row, column=1, sticky="w", pady=(6, 12))
        row += 1

        ttk.Button(pkt_btns, text="+ Aggiungi", command=add_packet).grid(row=0, column=0, padx=4)
        ttk.Button(pkt_btns, text="- Rimuovi", command=remove_packet).grid(row=0, column=1, padx=4)
        ttk.Button(pkt_btns, text="↑", command=move_packet_up, width=3).grid(row=0, column=2, padx=4)
        ttk.Button(pkt_btns, text="↓", command=move_packet_down, width=3).grid(row=0, column=3, padx=4)
        refresh_packets_list()

        
        def delete_bg():
            if bg in self.bgs:
                self.bgs.remove(bg)
            self.selected_bg = None
            self._redraw_all()
            self.attributes("-disabled", False)
            editor.destroy()

        # ----- FRAME PULSANTI -----
        buttons = ttk.Frame(editor, padding=(12, 6))
        buttons.pack(side="bottom", fill="x")
        
        ttk.Button(buttons, text="Elimina BG", command=delete_bg).pack(side="left")
        ttk.Button(buttons, text="Aggiorna BG", command=refresh_telegram_from_header).pack(side="left", padx=(8, 0))
        ttk.Button(buttons, text="Applica", command=apply).pack(side="right")


        # Ridimensiona automaticamente la finestra sul contenuto al primo avvio.
        editor.update_idletasks()
        req_w = editor.winfo_reqwidth()
        req_h = editor.winfo_reqheight()
        screen_w = editor.winfo_screenwidth()
        screen_h = editor.winfo_screenheight()
        max_w = int(screen_w * 0.95)
        max_h = int(screen_h * 0.95)
        target_w = min(req_w, max_w)
        target_h = min(req_h, max_h)
        pos_x = max((screen_w - target_w) // 2, 0)
        pos_y = max((screen_h - target_h) // 2, 0)
        editor.geometry(f"{target_w}x{target_h}+{pos_x}+{pos_y}")
        editor.minsize(target_w, target_h)

# ---------------------------------------
# Gestione editor RM 
# ---------------------------------------
    def _open_rm_editor(self, rm):
        editor = tk.Toplevel(self)
        editor.title("Proprietà RM")
        editor.geometry("420x180")
        editor.transient(self)
        editor.grab_set()



        row = 0
        frame = ttk.Frame(editor, padding=12)
        frame.pack(fill="both", expand=True)
        row = 0
        ttk.Label(frame, text="Ente:").grid(row=row, column=0, sticky="w")
        var_ente = tk.StringVar(value=rm.ente)
        ente_combo = ttk.Combobox(frame,textvariable=var_ente,values=["RBC1", "RBC2","RBC3", "RBC4","RBC5", "RBC6",],state="readonly",width=17)
        ente_combo.grid(row=row, column=1, sticky="w")
        row += 1
        ttk.Label(frame, text="Ritardo Msg:").grid(row=row, column=0, sticky="w")
        row = row + 1
        ttk.Label(frame, text="Periodicità Msg:").grid(row=row, column=0, sticky="w")
        row = row + 1
        ttk.Label(frame, text="Trigger Msg:").grid(row=row, column=0, sticky="w")
        row = row + 1
        ttk.Label(frame, text="Progressiva chilometrica RM (m):").grid(row=row, column=0, sticky="w")
        var_m = tk.DoubleVar(value=rm.world_m)
        ttk.Entry(frame, textvariable=var_m, width=20).grid(row=row, column=1, sticky="w")
        row += 1
        # -----------------------------
        # Telegramma RM HEX (completo)
        # -----------------------------
        ttk.Label(frame,text="Messaggio ERTMS HEX (completo):").grid(row=row, column=0, sticky="nw", pady=(12, 2))

        txt_hex = tk.Text(frame, height=4, width=42)
        txt_hex.grid(row=row, column=1, sticky="w")

        # inserisce il telegramma RM se presente
        txt_hex.insert("1.0", getattr(rm, "telegram_hex", "") or "")
        row += 1       

        ttk.Label(frame,text="Radio Message Header",font=("Segoe UI", 9, "bold")).grid(row=row, column=0, sticky="w", pady=(10, 4))
        row += 1

        for field in ertms_message.RADIO_COMMON_PREFIX_FIELDS:
            row = create_rm_header_field(frame, row, field, rm.header)

        def apply():
            rm.world_m = max(0.0, var_m.get())
            rm.ente = var_ente.get()

            new_hex = txt_hex.get("1.0", "end").strip()
            if new_hex:
                rm.telegram_hex = new_hex  # ✅ non sovrascrive se vuoto

            self._redraw_all()
            editor.destroy()

        def delete_rm():
            if rm in self.rms:
                self.rms.remove(rm)
            self._redraw_all()
            editor.destroy()

        buttons = ttk.Frame(editor, padding=(12, 6))
        buttons.pack(side="bottom", fill="x")
        ttk.Button(buttons, text="Elimina RM", command=delete_rm).pack(side="left")
        ttk.Button(buttons, text="Applica", command=apply).pack(side="right")


    def _on_mouse_up(self, _event: tk.Event):
        
        if self.tool == "bg_insert" and self.active_bg:
            self._open_bg_editor(self.active_bg)
            self.active_bg = None
            self.tool = "pan"
            self._update_tool_ui()
            return
    
        if self.tool == "rm_insert" and self.active_rm:
            self._open_rm_editor(self.active_rm)
            self.active_rm = None
            self.tool = "pan"
            self._update_tool_ui()
            return

        self.drag_start_x = None

    def _on_mouse_move(self, event: tk.Event):
        # Aggiorna la distanza dall'origine in metri vicino al cursore.
        # "Origine" -> world coordinate = view_offset_m + x_world_locale.
        if self.PIXELS_PER_METER <= 0:
            return

        try:
            world_m = self._world_m_from_screen_x(event.x)
        except Exception:
            return

        world_m = max(0.0, world_m)  # scala positiva

        x = max(0, min(self.canvas_w - 1, event.x + 10))
        y = max(0, min(self.canvas_h - 1, event.y + 6))

        if self.cursor_dist_text_id is not None:
            self.canvas.coords(self.cursor_dist_text_id, x, y)
            self.canvas.itemconfig(self.cursor_dist_text_id, text=f"{world_m:.0f} m")
        else:
            self.cursor_dist_text_id = self.canvas.create_text(
                x,
                y,
                text=f"{world_m:.0f} m",
                fill="#1f4cff",
                font=("Segoe UI", 9, "bold"),
                anchor="nw",
                tags=("cursor_dist",),
            )

    def _clear_measurements(self):
        # Rimuove righe rosse di misura e resetta i punti (solo overlay grafici).
        self.measure_start_m = None
        self.measure_end_m = None
        self._clear_measure_overlays(keep_start=False)
        self._redraw_all()

    def _clear_measure_overlays(self, keep_start: bool = False):
        if not keep_start and self.measure_line_start_id is not None:
            self.canvas.delete(self.measure_line_start_id)
            self.measure_line_start_id = None
        if self.measure_line_end_id is not None:
            self.canvas.delete(self.measure_line_end_id)
            self.measure_line_end_id = None
        if self.measure_text_id is not None:
            self.canvas.delete(self.measure_text_id)
            self.measure_text_id = None

    def _draw_measure_start(self, x_px: float):
        if self.measure_start_m is None:
            return
        x = self.pad_left + (self.measure_start_m - self.view_offset_m) * self.PIXELS_PER_METER
        y0 = 10
        y1 = self.canvas_h - 28
        self.measure_line_start_id = self.canvas.create_line(
            x, y0, x, y1, fill="red", width=2, tags=("measure",)
        )

    def _draw_measure_end(self, x_px: float):
        if self.measure_end_m is None:
            return
        x = self.pad_left + (self.measure_end_m - self.view_offset_m) * self.PIXELS_PER_METER
        y0 = 10
        y1 = self.canvas_h - 28
        self.measure_line_end_id = self.canvas.create_line(
            x, y0, x, y1, fill="red", width=2, tags=("measure",)
        )

    def _draw_measure_text(self):
        if self.measure_start_m is None or self.measure_end_m is None:
            return
        m0 = self.measure_start_m
        m1 = self.measure_end_m
        dist = abs(m1 - m0)

        # Mostra il testo in mezzo tra i due punti
        mid_m = (m0 + m1) / 2.0
        x_mid = self.pad_left + (mid_m - self.view_offset_m) * self.PIXELS_PER_METER

        # Testo sopra al righello
        y_text = self.canvas_h - 32
        if self.measure_text_id is not None:
            self.canvas.delete(self.measure_text_id)

        self.measure_text_id = self.canvas.create_text(
            x_mid,
            y_text,
            text=f"{dist:.0f} m",
            fill="#0b0b0b",
            font=("Segoe UI", 10, "bold"),
            anchor="s",
            tags=("measure",),
        )


    def _draw_bgs(self):
        for bg in self.bgs:
            x = self._screen_x_from_world(bg.world_m)
            y = self.track_y - 6
            if x < -40 or x > self.canvas_w + 40:
                continue

            # BG
            self.canvas.create_image(
                x,
                y,
                image=bg.image,
                anchor="s",
                tags=("bg",),
            )

            # Evidenzia BG selezionato
            if bg is self.selected_bg:
                self.canvas.create_rectangle(
                x - 10, y - 28,
                x + 10, y - 4,
                outline="#ff0000",
                width=1
                )

            # Colonnina
            self.canvas.create_line(
                x, y,
                x, self.track_y + self.rail_gap_px,
                fill="#111",
                width=2
            )

            # Metrica sotto
            self.canvas.create_text(
                x,
                self.track_y + self.rail_gap_px + 14,
                text=f"{int(bg.world_m)} m",
                fill="#0b0b0b",
                font=("Segoe UI", 9),
                anchor="n"
            )

    def _draw_rms(self):
        for rm in self.rms:
            x = self._screen_x_from_world(rm.world_m)
            y = self.track_y - 6

            if x < -40 or x > self.canvas_w + 40:
                continue

            self.canvas.create_image(x,y,image=rm.image,anchor="s",tags=("rm",),)
            # metrica sotto
            self.canvas.create_text(x,self.track_y + self.rail_gap_px + 28,text=f"{int(rm.world_m)} m",fill="#444",font=("Segoe UI", 9),anchor="n")
            # disegna evidenzia RM selezionato
            if rm is self.selected_rm:
                self.canvas.create_rectangle(
                    x - 10, y - 28,
                    x + 10, y - 4,
                    outline="#ff0000",
                    width=1
                )


    def _redraw_all(self, measure_only: bool = False):
        # Disegno "base"
        if not measure_only:
            self.canvas.delete("all")
            self._draw_track()
            self._draw_bgs()
            self._draw_ruler()
            self._draw_bgs()
            self._draw_rms()
            self._draw_ruler()


        # Disegno overlay misura (se presenti)
        if self.measure_start_m is not None:
            if self.measure_line_start_id is not None:
                self.canvas.delete(self.measure_line_start_id)
            self.measure_line_start_id = self.canvas.create_line(
                self.pad_left + (self.measure_start_m - self.view_offset_m) * self.PIXELS_PER_METER,
                10,
                self.pad_left + (self.measure_start_m - self.view_offset_m) * self.PIXELS_PER_METER,
                self.canvas_h - 28,
                fill="red",
                width=2,
                tags=("measure",),
            )

        if self.measure_end_m is not None:
            if self.measure_line_end_id is not None:
                self.canvas.delete(self.measure_line_end_id)
            self.measure_line_end_id = self.canvas.create_line(
                self.pad_left + (self.measure_end_m - self.view_offset_m) * self.PIXELS_PER_METER,
                10,
                self.pad_left + (self.measure_end_m - self.view_offset_m) * self.PIXELS_PER_METER,
                self.canvas_h - 28,
                fill="red",
                width=2,
                tags=("measure",),
            )
            self._draw_measure_text()

    def _draw_track(self):
        # Coordinate world visibili
        left_world = self._world_m_from_screen_x(0)
        right_world = self._world_m_from_screen_x(self.canvas_w)

        # Rotaia: due "binari" come linee nere sottili
        rail1_y = self.track_y
        rail2_y = self.track_y + self.rail_gap_px

        # linee base
        x_left = 0
        x_right = self.canvas_w
        self.canvas.create_line(x_left, rail1_y, x_right, rail1_y, fill="#111111", width=self.rail_thickness)
        self.canvas.create_line(x_left, rail2_y, x_right, rail2_y, fill="#111111", width=self.rail_thickness)

        # Traverse (sleeper)
        sleeper_start_n = math.floor(left_world / self.sleeper_spacing_m) 
        sleeper_end_n = math.ceil(right_world / self.sleeper_spacing_m)-1

        for n in range(sleeper_start_n, sleeper_end_n + 1):
            world_m = n * self.sleeper_spacing_m
            x = self._screen_x_from_world(world_m)
            if x < -50 or x > self.canvas_w + 50:
                continue

            # Piccole traverse rettangolari (stile "screenshot")
            y0 = self.track_y - 10
            y1 = rail2_y +10
            self.canvas.create_rectangle(
                x - self.sleeper_width /2,
                y0,
                x + self.sleeper_width /2,
                y0 + self.sleeper_height,
                fill="#0d0d0d",
                outline="",
            )
            self.canvas.create_rectangle(
                x - self.sleeper_width / 2,
                rail1_y + 8,
                x + self.sleeper_width / 2,
                rail1_y + 8 + self.sleeper_height,
                fill="#0d0d0d",
                outline="",
            )

    def _draw_ruler(self):
        # Righello blu con tick + numeri (stile screenshot)
        ruler_top_y = self.ruler_top_y
        baseline_y = ruler_top_y + 18

        left_world = self._world_m_from_screen_x(0)
        right_world = self._world_m_from_screen_x(self.canvas_w)

        minor = self.RULER_MINOR_STEP_M
        major = self.RULER_MAJOR_STEP_M
        label_step = self.RULER_LABEL_STEP_M

        # Primo tick multiplo minore >= left_world
        first_tick = math.floor(left_world / minor) * minor
        tick = first_tick

        while tick <= right_world + minor:
            x = self._screen_x_from_world(tick)
            if x >= -2 and x <= self.canvas_w + 2:
                is_major = (int(round(tick)) % major) == 0
                is_label = (int(round(tick)) % label_step) == 0

                tick_len = 18 if is_major else 10
                color = "#1f4cff"  # blu
                self.canvas.create_line(
                    x,
                    ruler_top_y,
                    x,
                    ruler_top_y + tick_len,
                    fill=color,
                    width=1,
                )

                # Piccola linea base (effetto simile allo screenshot)
                if is_major:
                    self.canvas.create_line(x, baseline_y, x, baseline_y + 6, fill=color, width=1)

                if is_label:
                    # Etichetta sotto
                    # Uso anchor "nw" per evitare che l'etichetta a x=0 venga tagliata a sinistra.
                    self.canvas.create_text(
                        x + 2,
                        baseline_y + 16,
                        text=str(int(round(tick))),
                        fill="#0b0b0b",
                        font=("Segoe UI", 9),
                        anchor="nw",
                    )
            tick += minor


if __name__ == "__main__":
    app = RotaiaViewer()
    app.mainloop()

