import ertms_field
"""
Base classes for ETCS Packet schemas v3.6.0.
"""

"""
Common header for ALL ETCS Packets.
"""
PACKET_COMMON_HEADER_FIELDS = [
    ertms_field.NID_PACKET,
    ertms_field.Q_DIR,
    ertms_field.L_PACKET,
]

class PacketSchema:
    """
    Base class for ETCS Packet schemas.

    Attributes:
        nid_packet (int): Packet identifier
        name (str): Human-readable name
        fields (list): ETCS fields AFTER the packet header
        loops (list): Optional looping structures (e.g. N_ITER based)
    """


class PacketSchema:
    nid_packet: int
    name: str

    # ✅ HEADER ETCS STANDARD
    packet_header_fields = PACKET_COMMON_HEADER_FIELDS

    fields: list = []
    loops: list = []
    conditional_fields: dict = {}
    conditional_blocks: list = []
    field_dependencies: dict = {}
    allowed_contexts = {"BG", "RBC", "RIU", "LOOP"}


class Packet0_VirtualBaliseCoverMarker(PacketSchema):
    """
    Packet 0 – Virtual Balise Cover marker
    Reference: Subset-026 §7.4.2.0

    NOTE:
    This packet has a special structure:
    - It does NOT contain Q_DIR
    - It does NOT contain L_PACKET
    """

    nid_packet = 0
    name = "Virtual Balise Cover marker"

    # Override: Packet 0 has NO standard packet header fields
    packet_header_fields = [ertms_field.NID_PACKET,]
    # Fields AFTER NID_PACKET
    fields = [ertms_field.NID_VBCMK,]
    allowed_contexts ={"BG"}

class Packet2_SystemVersionOrder(PacketSchema):
    """
    Packet 2 – System Version order
    Reference: Subset-026 §7.4.2.1
    """

    nid_packet = 2
    name = "System Version order"
    # Standard packet header is used (NID_PACKET, Q_DIR, L_PACKET)
    # Fields AFTER the packet header
    fields = [ertms_field.M_VERSION,]
    allowed_contexts ={"BG"}


class Packet3_NationalValues(PacketSchema):
    """
    Packet 3 – National Values
    Reference: Subset-026 §7.4.2.1.1
    """

    nid_packet = 3
    name = "National Values"

    # ------------------------------------------------------------
    # Fields AFTER packet header (SEQUENZA OBBLIGATORIA)
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.D_VALIDNV,
        ertms_field.NID_C,
        ertms_field.N_ITER,

        # --- Basic speed limits ---
        ertms_field.V_NVSHUNT,
        ertms_field.V_NVSTFF,
        ertms_field.V_NVONSIGHT,
        ertms_field.V_NVUNFIT,
        ertms_field.V_NVREL,
        ertms_field.D_NVROLL,

        # --- Permissions ---
        ertms_field.Q_NVSBTSPERM,
        ertms_field.Q_NVEMRRLS,
        ertms_field.Q_NVGUIPERM,
        ertms_field.Q_NVSBFBPERM,
        ertms_field.Q_NVINHSMICPERM,

        # --- Freight / braking ---
        ertms_field.V_NVALLOWOVTRP,
        ertms_field.V_NVSUPOVTRP,
        ertms_field.D_NVOVTRP,
        ertms_field.T_NVOVTRP,

        # --- NV Contact ---
        ertms_field.M_NVCONTACT,
        ertms_field.T_NVCONTACT,

        # --- Staff responsible ---
        ertms_field.M_NVDERUN,
        ertms_field.D_NVSTFF,

        # --- Adhesion & braking ---
        ertms_field.Q_NVDRIVER_ADHES,
        ertms_field.A_NVMAXREDADH1,
        ertms_field.A_NVMAXREDADH2,
        ertms_field.A_NVMAXREDADH3,

        # --- Local acceleration ---
        ertms_field.Q_NVLOCACC,
        ertms_field.M_NVAVADH,
        ertms_field.M_NVEBCL,

        # --- NKV ---
        ertms_field.Q_NVKINT,
        ertms_field.Q_NVKINTSET,
        ertms_field.A_NVP12,
        ertms_field.A_NVP23,

        ertms_field.V_NVKVINT,
        ertms_field.M_NVKVINT,

        # --- Brake distance ---
        ertms_field.L_NVKRINT,
        ertms_field.M_NVKRINT,
    ]

    # ------------------------------------------------------------
    # Conditional visibility (SEMPLIFICATA, compatibile col renderer)
    # ------------------------------------------------------------
    conditional_fields = {
        "Q_NVKINT": [
            ertms_field.Q_NVKINTSET,
            ertms_field.A_NVP12,
            ertms_field.A_NVP23,
        ],
        "Q_NVKINTSET": [
            ertms_field.V_NVKVINT,
            ertms_field.M_NVKVINT,
        ],
        "L_NVKRINT": [
            ertms_field.M_NVKRINT,
        ],
    }

    # ------------------------------------------------------------
    # Loops
    # ------------------------------------------------------------
    loops = [
        # additional national areas
        {
            "count_field": "N_ITER",
            "fields": [ertms_field.NID_C],
        },
        # additional NKV intervals
        {
            "count_field": "N_ITER",
            "fields": [
                ertms_field.V_NVKVINT,
                ertms_field.M_NVKVINT,
            ],
            "conditional_fields": {
                "Q_NVKINTSET": [
                    ertms_field.V_NVKVINT,
                    ertms_field.M_NVKVINT,
                ],
            },
        },
        # brake distance loop
        {
            "count_field": "N_ITER",
            "fields": [
                ertms_field.L_NVKRINT,
                ertms_field.M_NVKRINT,
            ],
            "conditional_fields": {
                "L_NVKRINT": [
                    ertms_field.M_NVKRINT,
                ],
            },
        }
    ]

    # ------------------------------------------------------------
    # Scaling dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_VALIDNV": {"scale_from": "Q_SCALE"},
        "D_NVROLL": {"scale_from": "Q_SCALE"},
        "D_NVOVTRP": {"scale_from": "Q_SCALE"},
        "D_NVSTFF": {"scale_from": "Q_SCALE"},
        "L_NVKRINT": {"scale_from": "Q_SCALE"},
    }


class Packet5_Linking(PacketSchema):
    """
    Packet 5 – Linking
    Reference: Subset-026 §7.4.2.2
    """

    nid_packet = 5
    name = "Linking"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.D_LINK,
        ertms_field.Q_NEWCOUNTRY,
        ertms_field.NID_C,
        ertms_field.NID_BG,
        ertms_field.Q_LINKORIENTATION,
        ertms_field.Q_LINKREACTION,
        ertms_field.Q_LOCACC,
        ertms_field.N_ITER,
    ]

    # ✅ CONDIZIONALITÀ A LIVELLO DI PACCHETTO
    # NID_C presente solo se Q_NEWCOUNTRY = 1
    conditional_fields = {
        "Q_NEWCOUNTRY": [
            ertms_field.NID_C,
        ],
    }

    # ------------------------------------------------------------
    # Loop on additional linked balises (k)
    # ------------------------------------------------------------
    loops = [
        {
            "count_field": "N_ITER",
            "fields": [
                ertms_field.D_LINK,
                ertms_field.Q_NEWCOUNTRY,
                ertms_field.NID_C,
                ertms_field.NID_BG,
                ertms_field.Q_LINKORIENTATION,
                ertms_field.Q_LINKREACTION,
                ertms_field.Q_LOCACC,
            ],
            # ✅ stessa regola anche nei loop
            "conditional_fields": {
                "Q_NEWCOUNTRY": [
                    ertms_field.NID_C,
                ],
            },
        }
    ]

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_LINK": {
            "scale_from": "Q_SCALE",
        }
    }

class Packet6_VirtualBaliseCoverOrder(PacketSchema):
    """
    Packet 6 – Virtual Balise Cover order
    Reference: Subset-026 §7.4.2.2.1
    """
    nid_packet = 6
    name = "Virtual Balise Cover order"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_VBCO,
        ertms_field.NID_VBCMK,
        ertms_field.NID_C,
    ]

    # ------------------------------------------------------------
    # Conditional fields
    # ------------------------------------------------------------
    conditional_blocks = [
        {
            "if": "Q_VBCO == 1",
            "fields": [
                ertms_field.T_VBC,
            ],
        }
    ]

    allowed_contexts ={"BG"}

class Packet12_Level1MovementAuthority(PacketSchema):
    """
    Packet 12 – Level 1 Movement Authority
    Reference: Subset-026 §7.4.2.3
    """

    nid_packet = 12
    name = "Level 1 Movement Authority"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.V_MAIN,
        ertms_field.V_EMA,
        ertms_field.T_EMA,
        ertms_field.N_ITER,
    ]

    # ------------------------------------------------------------
    # Loop: MA sections (k)
    # ------------------------------------------------------------

    loops = [
        {
            "count_field": "N_ITER",
            "fields": [
                ertms_field.L_SECTION,
                ertms_field.Q_SECTIONTIMER,

                # ✅ DEVONO ESSERE QUI
                ertms_field.T_SECTIONTIMER,
                ertms_field.D_SECTIONTIMERSTOPLOC,
            ],
            "conditional_fields": {
                "Q_SECTIONTIMER": [
                    ertms_field.T_SECTIONTIMER,
                    ertms_field.D_SECTIONTIMERSTOPLOC,
                ],
            },
        }]


    # ------------------------------------------------------------
    # Tail fields (GLOBAL end of authority)
    # ------------------------------------------------------------
    tail_fields = [
        ertms_field.L_ENDSECTION,
        ertms_field.Q_SECTIONTIMER,
        ertms_field.Q_ENDTIMER,
        ertms_field.Q_DANGERPOINT,
        ertms_field.Q_OVERLAP,
    ]

    # ------------------------------------------------------------
    # Ordered conditional tail blocks (STRICT ORDER)
    # ------------------------------------------------------------
    conditional_blocks = [
        {
            "if": "Q_SECTIONTIMER",
            "fields": [
                ertms_field.T_SECTIONTIMER,
                ertms_field.D_SECTIONTIMERSTOPLOC,
            ],
        },
        {
            "if": "Q_ENDTIMER",
            "fields": [
                ertms_field.T_ENDTIMER,
                ertms_field.D_ENDTIMERSTARTLOC,
            ],
        },
        {
            "if": "Q_DANGERPOINT",
            "fields": [
                ertms_field.D_DP,
                ertms_field.V_RELEASEDP,
            ],
        },
        {
            "if": "Q_OVERLAP",
            "fields": [
                ertms_field.D_STARTOL,
                ertms_field.T_OL,
                ertms_field.D_OL,
                ertms_field.V_RELEASEOL,
            ],
        },
    ]

    # ------------------------------------------------------------
    # Scaling dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "L_SECTION": {"scale_from": "Q_SCALE"},
        "D_SECTIONTIMERSTOPLOC": {"scale_from": "Q_SCALE"},
        "L_ENDSECTION": {"scale_from": "Q_SCALE"},
        "D_ENDTIMERSTARTLOC": {"scale_from": "Q_SCALE"},
        "D_DP": {"scale_from": "Q_SCALE"},
        "D_STARTOL": {"scale_from": "Q_SCALE"},
        "D_OL": {"scale_from": "Q_SCALE"},
    }

    allowed_contexts = {"BG", "RIU"}

class Packet13_StaffResponsibleDistanceInformation(PacketSchema):
    """
    Packet 13 – Staff Responsible distance Information from loop
    Reference: Subset-026 §7.4.2.3.1
    """

    nid_packet = 13
    name = "Staff Responsible distance Information"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,

        # Main signal balise group
        ertms_field.Q_NEWCOUNTRY,
        ertms_field.NID_C,
        ertms_field.NID_BG,

        # Reference balise
        ertms_field.Q_NEWCOUNTRY,
        ertms_field.NID_C,
        ertms_field.NID_BG,

        ertms_field.D_SR,
        ertms_field.N_ITER,
    ]

    # ------------------------------------------------------------
    # Loop N_ITER (k): additional staff responsible distances
    # ------------------------------------------------------------
    loops = [
        {
            "count_field": "N_ITER",
            "fields": [
                ertms_field.Q_NEWCOUNTRY,
                ertms_field.NID_C,
                ertms_field.NID_BG,
                ertms_field.D_SR,
            ],
            "conditional_fields": {
                "Q_NEWCOUNTRY": [
                    ertms_field.NID_C,
                ],
            },
        }
    ]

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_SR": {
            "scale_from": "Q_SCALE",
        }
    }
    allowed_contexts ={"LOOP"}

class Packet15_MovementAuthority(PacketSchema):
    """
    Packet 15 – Level 2/3 Movement Authority
    Reference: Subset-026 §7.4.2.4
    """

    nid_packet = 15
    name = "Level 2/3 Movement Authority"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.V_EMA,
        ertms_field.T_EMA,
        ertms_field.N_ITER,
    ]

    # ------------------------------------------------------------
    # Intermediate sections (k)
    # ------------------------------------------------------------
    loops = [
        {
            "count_field": "N_ITER",
            "fields": [
                ertms_field.L_SECTION,
                ertms_field.Q_SECTIONTIMER,
            ],
            "conditional_fields": {
                "Q_SECTIONTIMER": [
                    ertms_field.T_SECTIONTIMER,
                    ertms_field.D_SECTIONTIMERSTOPLOC,
                ],
            },
        }
    ]

    # ------------------------------------------------------------
    # End Section (always present)
    # ------------------------------------------------------------
    tail_fields = [
        ertms_field.L_ENDSECTION,
        ertms_field.Q_SECTIONTIMER,
    ]

    # ------------------------------------------------------------
    # Ordered conditional tail blocks (STRICT ORDER!)
    # ------------------------------------------------------------
    conditional_blocks = [
        # End section timer
        {
            "if": "Q_SECTIONTIMER",
            "fields": [
                ertms_field.T_SECTIONTIMER,
                ertms_field.D_SECTIONTIMERSTOPLOC,
            ],
        },

        # End timer
        {
            "flag": ertms_field.Q_ENDTIMER,
            "fields": [
                ertms_field.T_ENDTIMER,
                ertms_field.D_ENDTIMERSTARTLOC,
            ],
        },

        # Danger point
        {
            "flag": ertms_field.Q_DANGERPOINT,
            "fields": [
                ertms_field.D_DP,
                ertms_field.V_RELEASEDP,
            ],
        },

        # Overlap
        {
            "flag": ertms_field.Q_OVERLAP,
            "fields": [
                ertms_field.D_STARTOL,
                ertms_field.T_OL,
                ertms_field.D_OL,
                ertms_field.V_RELEASEOL,
            ],
        },
    ]

    # ------------------------------------------------------------
    # Scaling dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "L_SECTION": {"scale_from": "Q_SCALE"},
        "D_SECTIONTIMERSTOPLOC": {"scale_from": "Q_SCALE"},
        "L_ENDSECTION": {"scale_from": "Q_SCALE"},
        "D_ENDTIMERSTARTLOC": {"scale_from": "Q_SCALE"},
        "D_DP": {"scale_from": "Q_SCALE"},
        "D_STARTOL": {"scale_from": "Q_SCALE"},
        "D_OL": {"scale_from": "Q_SCALE"},
    }
    allowed_contexts = {"RBC"}

class Packet16_RepositioningInformation(PacketSchema):
    """
    Packet 16 – Repositioning Information
    Reference: Subset-026 §7.4.2.5
    """

    nid_packet = 16
    name = "Repositioning Information"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.L_SECTION,
    ]

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "L_SECTION": {
            "scale_from": "Q_SCALE",
        }
    }

    allowed_contexts = {"BG"}

class Packet21_GradientProfile(PacketSchema):
    """
    Packet 21 - Gradient Profile
    Reference: Subset-026 §7.4.2.6
    """
    nid_packet = 21
    name = "Gradient Profile"
    # ------------------------------------------------------------
    # Fields AFTER the common packet header (NID_PACKET, Q_DIR, L_PACKET)
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.D_GRADIENT,
        ertms_field.Q_GDIR,
        ertms_field.G_A,
        ertms_field.N_ITER,
    ]
    # ------------------------------------------------------------
    # Loop on gradient profile sections (k)
    # ------------------------------------------------------------
    loops = [
        {
            "count_field": "N_ITER",
            "fields": [
                ertms_field.D_GRADIENT,
                ertms_field.Q_GDIR,
                ertms_field.G_A,
            ],
        }
    ]
    # ------------------------------------------------------------
    # Semantic dependencies (scaling with Q_SCALE)
    # ------------------------------------------------------------
    field_dependencies = {
        "D_GRADIENT": {
            "scale_from": "Q_SCALE",
        }
    }



class Packet27_InternationalStaticSpeedProfile(PacketSchema):

    nid_packet = 27
    name = "International Static Speed Profile"

    # ------------------------------------------------------------
    # Fixed part
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.D_STATIC,
        ertms_field.V_STATIC,
        ertms_field.Q_FRONT,

        # 🔴 primo N_ITER (n)
        {
            "field": ertms_field.N_ITER,
            "key": "N_ITER_N",
        },
    ]

    # ------------------------------------------------------------
    # Base Differential Part
    # ------------------------------------------------------------
    pre_loop_blocks = [
        {
            "if": {
                "field": "N_ITER_N",
                "gte": 1,
            },
            "title": "Base Differential Part",
            "fields": [
                ertms_field.Q_DIFF,
            ],
            "conditional_blocks": [
                {
                    "if": {"field": "Q_DIFF", "equals": [0]},
                    "fields": [ertms_field.NC_CDDIFF],
                },
                {
                    "if": {"field": "Q_DIFF", "equals": [1, 2]},
                    "fields": [ertms_field.NC_DIFF],
                },
                {
                    "if": "always",
                    "fields": [ertms_field.V_DIFF],
                },
            ],
        }
    ]

    # ------------------------------------------------------------
    # 🔴 secondo N_ITER (k)
    # ------------------------------------------------------------
    post_preloop_fields = [
        {
            "field": ertms_field.N_ITER,
            "key": "N_ITER_K",
        }
    ]

    # ------------------------------------------------------------
    # Loop k
    # ------------------------------------------------------------
    loops = [
        {
            "count_field": "N_ITER_K",
            "fields": [
                ertms_field.D_STATIC,
                ertms_field.V_STATIC,
                ertms_field.Q_FRONT,

                # 🔴 terzo N_ITER (m)
                {
                    "field": ertms_field.N_ITER,
                    "key": "N_ITER_M",
                },
            ],
            "loops": [
                {
                    "count_field": "N_ITER_M",
                    "fields": [
                        ertms_field.Q_DIFF,
                    ],
                    "conditional_blocks": [
                        {
                            "if": {"field": "Q_DIFF", "equals": [0]},
                            "fields": [ertms_field.NC_CDDIFF],
                        },
                        {
                            "if": {"field": "Q_DIFF", "equals": [1, 2]},
                            "fields": [ertms_field.NC_DIFF],
                        },
                        {
                            "if": "always",
                            "fields": [ertms_field.V_DIFF],
                        },
                    ],
                }
            ],
        }
    ]

    # ------------------------------------------------------------
    # Scaling dependencies
    # ------------------------------------------------------------

    field_dependencies = {
        "D_STATIC": {"scale_from": "Q_SCALE"},
    }




class Packet39_TrackConditionChangeOfTractionSystem(PacketSchema):
    """
    Packet 39 – Track Condition Change of traction system
    Reference: Subset-026 §7.4.2.8
    """

    nid_packet = 39
    name = "Track Condition Change of traction system"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.D_TRACTION,
        ertms_field.M_VOLTAGE,
        ertms_field.NID_CTRACTION,
    ]

    # ------------------------------------------------------------
    # Conditional fields
    # ------------------------------------------------------------
    conditional_blocks = [
        {
            "if": "M_VOLTAGE != 0",
            "fields": [
                ertms_field.NID_CTRACTION,
            ],
        }
    ]

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_TRACTION": {
            "scale_from": "Q_SCALE",
        }
    }

class Packet40_TrackConditionChangeOfAllowedCurrentConsumption(PacketSchema):
    """
    Packet 40 – Track Condition Change of allowed current consumption
    Reference: Subset-026 §7.4.2.8.1
    """

    nid_packet = 40
    name = "Track Condition Change of allowed current consumption"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.D_CURRENT,
        ertms_field.M_CURRENT,
    ]

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_CURRENT": {
            "scale_from": "Q_SCALE",
        }
    }

class Packet41_LevelTransitionOrder(PacketSchema):
    """
    Packet 41 – Level Transition Order
    Reference: Subset-026 §7.4.2.9
    """

    nid_packet = 41
    name = "Level Transition Order"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.D_LEVELTR,
        ertms_field.M_LEVELTR,
        ertms_field.NID_NTC,
        ertms_field.L_ACKLEVELTR,
        ertms_field.N_ITER,
    ]

    # ------------------------------------------------------------
    # Conditional fields (base part)
    # ------------------------------------------------------------
    conditional_blocks = [
        {
            "if": "M_LEVELTR == 1",
            "fields": [
                ertms_field.NID_NTC,
            ],
        }
    ]

    # ------------------------------------------------------------
    # Loop N_ITER (k): subsequent level transitions
    # ------------------------------------------------------------
    loops = [
        {
            "count_field": "N_ITER",
            "fields": [
                ertms_field.M_LEVELTR,
                ertms_field.NID_NTC,
                ertms_field.L_ACKLEVELTR,
            ],
            "conditional_fields": {
                "M_LEVELTR": [
                    ertms_field.NID_NTC,
                ],
            },
        }
    ]

class Packet42_SessionManagement(PacketSchema):
    """
    Packet 42 – Session Management
    Reference: Subset-026 §7.4.2.10
    """

    nid_packet = 42
    name = "Session Management"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_RBC,
        ertms_field.NID_C,
        ertms_field.NID_RBC,
        ertms_field.NID_RADIO,
        ertms_field.Q_SLEEPSESSION,
    ]

    # ------------------------------------------------------------
    # Conditional fields
    # ------------------------------------------------------------
    conditional_blocks = [
        {
            "if": "Q_RBC == 1",
            "fields": [
                ertms_field.NID_C,
                ertms_field.NID_RBC,
            ],
        },
        {
            "if": "NID_RBC != 0",
            "fields": [
                ertms_field.NID_RADIO,
            ],
        }
    ]

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_LEVELTR": {"scale_from": "Q_SCALE"},
        "L_ACKLEVELTR": {"scale_from": "Q_SCALE"},
    }
    
    allowed_contexts = {"BG", "RBC"}

class Packet44_DataUsedByExternalApplications(PacketSchema):
    """
    Packet 44 – Data used by applications outside the ERTMS/ETCS system
    Reference: Subset-026 §7.4.2.11

    NOTE:
    - The content after NID_XUSER is application-specific.
    - ETCS core does not interpret it.
    """

    nid_packet = 44
    name = "Data used by external applications"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.NID_XUSER,
        ertms_field.NID_NTC,
    ]

    # ------------------------------------------------------------
    # Conditional fields
    # ------------------------------------------------------------
    conditional_blocks = [
        {
            "if": "NID_XUSER == 102",
            "fields": [
                ertms_field.NID_NTC,
            ],
        }
    ]

    # NOTE:
    # Remaining payload is application-specific and intentionally
    # not modelled at ETCS core level.


class Packet45_RadioNetworkRegistration(PacketSchema):
    """
    Packet 45 – Radio Network registration
    Reference: Subset-026 §7.4.2.11.1
    """

    nid_packet = 45
    name = "Radio Network registration"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.NID_MN,
    ]

    allowed_contexts = {"BG", "RBC", "RIU"}

class Packet46_ConditionalLevelTransitionOrder(PacketSchema):
    """
    Packet 46 – Conditional Level Transition Order
    Reference: Subset-026 §7.4.2.11.2
    """

    nid_packet = 46
    name = "Conditional Level Transition Order"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.M_LEVELTR,
        ertms_field.NID_NTC,
        ertms_field.N_ITER,
    ]

    # ------------------------------------------------------------
    # Conditional fields (base part)
    # ------------------------------------------------------------
    conditional_blocks = [
        {
            "if": "M_LEVELTR == 1",
            "fields": [
                ertms_field.NID_NTC,
            ],
        }
    ]

    # ------------------------------------------------------------
    # Loop N_ITER (k): subsequent conditional transitions
    # ------------------------------------------------------------
    loops = [
        {
            "count_field": "N_ITER",
            "fields": [
                ertms_field.M_LEVELTR,
                ertms_field.NID_NTC,
            ],
            "conditional_fields": {
                "M_LEVELTR": [
                    ertms_field.NID_NTC,
                ],
            },
        }
    ]

    allowed_contexts = {"BG"}

class Packet49_ListOfBalisesForSHArea(PacketSchema):
    """
    Packet 49 – List of balises for SH Area
    Reference: Subset-026 §7.4.2.12
    """

    nid_packet = 49
    name = "List of balises for SH Area"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [ertms_field.N_ITER,]

    # ------------------------------------------------------------
    # Loop N_ITER (k): balise groups in SH area
    # ------------------------------------------------------------
    loops = [
        {
            "count_field": "N_ITER",
            "fields": [
                ertms_field.Q_NEWCOUNTRY,
                ertms_field.NID_C,
                ertms_field.NID_BG,
            ],
            "conditional_fields": {
                "Q_NEWCOUNTRY": [
                    ertms_field.NID_C,
                ],
            },
        }
    ]

class Packet51_AxleLoadSpeedProfile(PacketSchema):
    """
    Packet 51 – Axle Load Speed Profile
    Reference: Subset-026 §7.4.2.13
    """

    nid_packet = 51
    name = "Axle Load Speed Profile"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.Q_TRACKINIT,
    ]

    # ------------------------------------------------------------
    # Conditional initial distance
    # ------------------------------------------------------------
    conditional_blocks = [
        {
            "if": "Q_TRACKINIT == 1",
            "fields": [
                ertms_field.D_TRACKINIT,
            ],
        }
    ]

    # ------------------------------------------------------------
    # Main profile structure
    # ------------------------------------------------------------
    loops = [
        # Base axle load section
        {
            "count_field": None,  # single occurrence
            "fields": [
                ertms_field.D_AXLELOAD,
                ertms_field.L_AXLELOAD,
                ertms_field.Q_FRONT,
                ertms_field.N_ITER,
            ],

            # Loop on axle load categories (n)
            "loops": [
                {
                    "count_field": "N_ITER",
                    "fields": [
                        ertms_field.M_AXLELOADCAT,
                        ertms_field.V_AXLELOAD,
                    ],
                }
            ],
        },

        # Additional axle load sections (k)
        {
            "count_field": ertms_field.N_ITER,
            "fields": [
                ertms_field.D_AXLELOAD,
                ertms_field.L_AXLELOAD,
                ertms_field.Q_FRONT,
                ertms_field.N_ITER,
            ],

            # Loop on axle load categories (k,m)
            "loops": [
                {
                    "count_field": "N_ITER",
                    "fields": [
                        ertms_field.M_AXLELOADCAT,
                        ertms_field.V_AXLELOAD,
                    ],
                }
            ],
        }
    ]

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_TRACKINIT": {"scale_from": "Q_SCALE"},
        "D_AXLELOAD": {"scale_from": "Q_SCALE"},
        "L_AXLELOAD": {"scale_from": "Q_SCALE"},
    }

class Packet52_PermittedBrakingDistanceInformation(PacketSchema):
    """
    Packet 52 – Permitted Braking Distance Information
    Reference: Subset-026 §7.4.2.13.1
    """

    nid_packet = 52
    name = "Permitted Braking Distance Information"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.Q_TRACKINIT,
    ]

    # ------------------------------------------------------------
    # Conditional initial distance
    # ------------------------------------------------------------
    conditional_blocks = [
        {
            "if": "Q_TRACKINIT == 1",
            "fields": [
                ertms_field.D_TRACKINIT,
            ],
        }
    ]

    # ------------------------------------------------------------
    # Main Braking Distance Profile
    # ------------------------------------------------------------
    loops = [
        # Base braking distance information
        {
            "count_field": None,  # single occurrence
            "fields": [
                ertms_field.D_PBD,
                ertms_field.Q_GDIR,
                ertms_field.G_PBDSR,
                ertms_field.Q_PBDSR,
                ertms_field.D_PBDSR,
                ertms_field.L_PBDSR,
                ertms_field.N_ITER,
            ],
        },

        # Additional braking distance sections (k)
        {
            "count_field": ertms_field.N_ITER,
            "fields": [
                ertms_field.D_PBD,
                ertms_field.Q_GDIR,
                ertms_field.G_PBDSR,
                ertms_field.Q_PBDSR,
                ertms_field.D_PBDSR,
                ertms_field.L_PBDSR,
            ],
        }
    ]

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_TRACKINIT": {"scale_from": "Q_SCALE"},
        "D_PBD": {"scale_from": "Q_SCALE"},
        "D_PBDSR": {"scale_from": "Q_SCALE"},
        "L_PBDSR": {"scale_from": "Q_SCALE"},
    }

class Packet57_MovementAuthorityRequestParameters(PacketSchema):
    """
    Packet 57 – Movement Authority Request Parameters
    Reference: Subset-026 §7.4.2.14
    """

    nid_packet = 57
    name = "Movement Authority Request Parameters"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.T_MAR,
        ertms_field.T_TIMEOUTRQST,
        ertms_field.T_CYCRQST,
    ]

    allowed_contexts = {"RBC"}

class Packet58_PositionReportParameters(PacketSchema):
    """
    Packet 58 – Position Report Parameters
    Reference: Subset-026 §7.4.2.15
    """

    nid_packet = 58
    name = "Position Report Parameters"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.T_CYCLOC,
        ertms_field.D_CYCLOC,
        ertms_field.M_LOC,
        ertms_field.N_ITER,
    ]

    # ------------------------------------------------------------
    # Loop N_ITER (k): additional location reporting rules
    # ------------------------------------------------------------
    loops = [
        {
            "count_field": "N_ITER",
            "fields": [
                ertms_field.D_LOC,
                ertms_field.Q_LGTLOC,
            ],
        }
    ]

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_CYCLOC": {"scale_from": "Q_SCALE"},
        "D_LOC": {"scale_from": "Q_SCALE"},
    }

    allowed_contexts = {"RBC"}

class Packet63_ListofBalisesinSRAuthority(PacketSchema):
    """
    Packet 63 - List of Balises in SR Authority
    Reference: Subset-026 §7.4.3 / §7.5.2
    """
    nid_packet = 63
    name = "List of Balises in SR Authority"
    # Campi DOPO l'header di packet (NID_PACKET, Q_DIR, L_PACKET)
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.N_ITER,
    ]
    # Loop N_ITER
    loops = [
        {
            "count_field": ertms_field.N_ITER,
            "fields": [
                ertms_field.D_STATIC,
                ertms_field.V_STATIC,
            ],
        }
    ]
    # Dipendenze semantiche
    field_dependencies = {
        "D_STATIC": {
            "scale_from": ertms_field.Q_SCALE,
        }
    }

    allowed_contexts = {"RBC"}

class Packet64_InhibitionOfRevocableTSRs(PacketSchema):
    """
    Packet 64 – Inhibition of revocable TSRs from balises in Level 2/3
    Reference: Subset-026 §7.4.2.16.1
    """

    nid_packet = 64
    name = "Inhibition of revocable TSRs from balises in L2/L3"

    # ------------------------------------------------------------
    # No fields AFTER the packet header
    # ------------------------------------------------------------
    fields = []

    allowed_contexts = {"RBC"}

class Packet65_TemporarySpeedRestriction(PacketSchema):
    """
    Packet 65 – Temporary Speed Restriction
    Reference: Subset-026 §7.4.2.17
    """

    nid_packet = 65
    name = "Temporary Speed Restriction"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.NID_TSR,
        ertms_field.D_TSR,
        ertms_field.L_TSR,
        ertms_field.Q_FRONT,
        ertms_field.V_TSR,
    ]

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_TSR": {"scale_from": "Q_SCALE"},
        "L_TSR": {"scale_from": "Q_SCALE"},
    }

class Packet66_TemporarySpeedRestrictionRevocation(PacketSchema):
    """
    Packet 66 – Temporary Speed Restriction Revocation
    Reference: Subset-026 §7.4.2.18
    """

    nid_packet = 66
    name = "Temporary Speed Restriction Revocation"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.NID_TSR,
    ]

class Packet67_TrackConditionBigMetalMasses(PacketSchema):
    """
    Packet 67 – Track Condition Big Metal Masses
    Reference: Subset-026 §7.4.2.19
    """

    nid_packet = 67
    name = "Track Condition Big Metal Masses"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.D_TRACKCOND,
        ertms_field.L_TRACKCOND,
        ertms_field.N_ITER,
    ]

    # ------------------------------------------------------------
    # Loop N_ITER (k): additional track condition sections
    # ------------------------------------------------------------
    loops = [
        {
            "count_field": "N_ITER",
            "fields": [
                ertms_field.D_TRACKCOND,
                ertms_field.L_TRACKCOND,
            ],
        }
    ]

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_TRACKCOND": {"scale_from": "Q_SCALE"},
        "L_TRACKCOND": {"scale_from": "Q_SCALE"},
    }

    allowed_contexts = {"BG"}

class Packet68_TrackCondition(PacketSchema):
    """
    Packet 68 – Track Condition
    Reference: Subset-026 §7.4.2.20
    """

    nid_packet = 68
    name = "Track Condition"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.Q_TRACKINIT,
    ]

    # ------------------------------------------------------------
    # Conditional initial distance
    # ------------------------------------------------------------
    conditional_blocks = [
        {
            "if": "Q_TRACKINIT == 1",
            "fields": [
                ertms_field.D_TRACKINIT,
            ],
        }
    ]

    # ------------------------------------------------------------
    # Track condition profile
    # ------------------------------------------------------------
    loops = [
        # Base track condition section
        {
            "count_field": None,  # single occurrence
            "fields": [
                ertms_field.D_TRACKCOND,
                ertms_field.L_TRACKCOND,
                ertms_field.M_TRACKCOND,
                ertms_field.N_ITER,
            ],
        },

        # Additional track condition sections (k)
        {
            "count_field": ertms_field.N_ITER,
            "fields": [
                ertms_field.D_TRACKCOND,
                ertms_field.L_TRACKCOND,
                ertms_field.M_TRACKCOND,
            ],
        }
    ]

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_TRACKINIT": {"scale_from": "Q_SCALE"},
        "D_TRACKCOND": {"scale_from": "Q_SCALE"},
        "L_TRACKCOND": {"scale_from": "Q_SCALE"},
    }

class Packet69_TrackConditionStationPlatforms(PacketSchema):
    """
    Packet 69 – Track Condition Station Platforms
    Reference: Subset-026 §7.4.2.20.1
    """

    nid_packet = 69
    name = "Track Condition Station Platforms"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.Q_TRACKINIT,
    ]

    # ------------------------------------------------------------
    # Conditional initial distance
    # ------------------------------------------------------------
    conditional_blocks = [
        {
            "if": "Q_TRACKINIT == 1",
            "fields": [
                ertms_field.D_TRACKINIT,
            ],
        }
    ]

    # ------------------------------------------------------------
    # Station platform profile
    # ------------------------------------------------------------
    loops = [
        # Base platform section
        {
            "count_field": None,  # single occurrence
            "fields": [
                ertms_field.D_TRACKCOND,
                ertms_field.L_TRACKCOND,
                ertms_field.M_PLATFORM,
                ertms_field.Q_PLATFORM,
                ertms_field.N_ITER,
            ],
        },

        # Additional platform sections (k)
        {
            "count_field": ertms_field.N_ITER,
            "fields": [
                ertms_field.D_TRACKCOND,
                ertms_field.L_TRACKCOND,
                ertms_field.M_PLATFORM,
                ertms_field.Q_PLATFORM,
            ],
        }
    ]

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_TRACKINIT": {"scale_from": "Q_SCALE"},
        "D_TRACKCOND": {"scale_from": "Q_SCALE"},
        "L_TRACKCOND": {"scale_from": "Q_SCALE"},
    }

class Packet70_RouteSuitabilityData(PacketSchema):
    """
    Packet 70 – Route Suitability Data
    Reference: Subset-026 §7.4.2.21
    """

    nid_packet = 70
    name = "Route Suitability Data"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.Q_TRACKINIT,
    ]

    # ------------------------------------------------------------
    # Conditional initial distance
    # ------------------------------------------------------------
    conditional_blocks = [
        {
            "if": "Q_TRACKINIT == 1",
            "fields": [
                ertms_field.D_TRACKINIT,
            ],
        }
    ]

    # ------------------------------------------------------------
    # Route suitability profile
    # ------------------------------------------------------------
    loops = [
        # Base route suitability section
        {
            "count_field": None,  # single occurrence
            "fields": [
                ertms_field.D_SUITABILITY,
                ertms_field.Q_SUITABILITY,
                ertms_field.M_LINEGAUGE,
                ertms_field.M_AXLELOADCAT,
                ertms_field.M_VOLTAGE,
                ertms_field.NID_CTRACTION,
                ertms_field.N_ITER,
            ],
            "conditional_fields": {
                "Q_SUITABILITY": [
                    ertms_field.M_LINEGAUGE,
                    ertms_field.M_AXLELOADCAT,
                    ertms_field.M_VOLTAGE,
                ],
                "M_VOLTAGE": [
                    ertms_field.NID_CTRACTION,
                ],
            },
        },

        # Additional route suitability sections (k)
        {
            "count_field": ertms_field.N_ITER,
            "fields": [
                ertms_field.D_SUITABILITY,
                ertms_field.Q_SUITABILITY,
                ertms_field.M_LINEGAUGE,
                ertms_field.M_AXLELOADCAT,
                ertms_field.M_VOLTAGE,
                ertms_field.NID_CTRACTION,
            ],
            "conditional_fields": {
                "Q_SUITABILITY": [
                    ertms_field.M_LINEGAUGE,
                    ertms_field.M_AXLELOADCAT,
                    ertms_field.M_VOLTAGE,
                ],
                "M_VOLTAGE": [
                    ertms_field.NID_CTRACTION,
                ],
            },
        }
    ]

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_TRACKINIT": {"scale_from": "Q_SCALE"},
        "D_SUITABILITY": {"scale_from": "Q_SCALE"},
    }

class Packet71_AdhesionFactor(PacketSchema):
    """
    Packet 71 – Adhesion factor
    Reference: Subset-026 §7.4.2.22

    This packet is used when the trackside requests a change of the
    adhesion factor to be used in the brake model.
    """

    nid_packet = 71
    name = "Adhesion factor"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.D_ADHESION,
        ertms_field.L_ADHESION,
        ertms_field.M_ADHESION,
    ]

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_ADHESION": {"scale_from": "Q_SCALE"},
        "L_ADHESION": {"scale_from": "Q_SCALE"},
    }

class Packet72_PlainTextMessage(PacketSchema):
    """
    Packet 72 – Packet for sending plain text messages
    Reference: Subset-026 §7.4.2.23
    """

    nid_packet = 72
    name = "Plain text message"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.Q_TEXTCLASS,
        ertms_field.Q_TEXTDISPLAY,
    ]

    # ------------------------------------------------------------
    # Ordered conditional blocks (STRICT ORDER)
    # ------------------------------------------------------------
    conditional_blocks = [

        # --------------------------------------------------------
        # Start event
        # --------------------------------------------------------
        {
            "if": "always",
            "fields": [
                ertms_field.D_TEXTDISPLAY,
                ertms_field.M_MODETEXTDISPLAY,
                ertms_field.M_LEVELTEXTDISPLAY,
            ],
        },
        {
            "if": "M_LEVELTEXTDISPLAY == 1",
            "fields": [
                ertms_field.NID_NTC,
            ],
        },

        # --------------------------------------------------------
        # End event
        # --------------------------------------------------------
        {
            "if": "always",
            "fields": [
                ertms_field.L_TEXTDISPLAY,
                ertms_field.T_TEXTDISPLAY,
                ertms_field.M_MODETEXTDISPLAY,
                ertms_field.M_LEVELTEXTDISPLAY,
            ],
        },
        {
            "if": "M_LEVELTEXTDISPLAY == 1",
            "fields": [
                ertms_field.NID_NTC,
            ],
        },

        # --------------------------------------------------------
        # Text confirmation
        # --------------------------------------------------------
        {
            "if": "always",
            "fields": [
                ertms_field.Q_TEXTCONFIRM,
            ],
        },
        {
            "if": "Q_TEXTCONFIRM != 0",
            "fields": [
                ertms_field.Q_CONFTEXTDISPLAY,
                ertms_field.Q_TEXTREPORT,
            ],
        },
        {
            "if": "Q_TEXTREPORT == 1",
            "fields": [
                ertms_field.NID_TEXTMESSAGE,
                ertms_field.NID_C,
                ertms_field.NID_RBC,
            ],
        },

        # --------------------------------------------------------
        # Text payload
        # --------------------------------------------------------
        {
            "if": "always",
            "fields": [
                ertms_field.L_TEXT,
            ],
        },
    ]

    # ------------------------------------------------------------
    # Loop on text characters
    # ------------------------------------------------------------
    loops = [
        {
            "count_field": "L_TEXT",
            "fields": [
                ertms_field.X_TEXT,
            ],
        }
    ]

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_TEXTDISPLAY": {"scale_from": "Q_SCALE"},
    }

    allowed_contexts = {"BG","RBC"}

class Packet76_FixedTextMessage(PacketSchema):
    """
    Packet 76 – Packet for sending fixed text messages
    Reference: Subset-026 §7.4.2.24
    """

    nid_packet = 76
    name = "Fixed text message"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.Q_TEXTCLASS,
        ertms_field.Q_TEXTDISPLAY,
    ]

    # ------------------------------------------------------------
    # Ordered conditional blocks (STRICT ORDER)
    # ------------------------------------------------------------
    conditional_blocks = [

        # --------------------------------------------------------
        # Start event
        # --------------------------------------------------------
        {
            "if": "always",
            "fields": [
                ertms_field.D_TEXTDISPLAY,
                ertms_field.M_MODETEXTDISPLAY,
                ertms_field.M_LEVELTEXTDISPLAY,
            ],
        },
        {
            "if": "M_LEVELTEXTDISPLAY == 1",
            "fields": [
                ertms_field.NID_NTC,
            ],
        },

        # --------------------------------------------------------
        # End event
        # --------------------------------------------------------
        {
            "if": "always",
            "fields": [
                ertms_field.L_TEXTDISPLAY,
                ertms_field.T_TEXTDISPLAY,
                ertms_field.M_MODETEXTDISPLAY,
                ertms_field.M_LEVELTEXTDISPLAY,
            ],
        },
        {
            "if": "M_LEVELTEXTDISPLAY == 1",
            "fields": [
                ertms_field.NID_NTC,
            ],
        },

        # --------------------------------------------------------
        # Text confirmation
        # --------------------------------------------------------
        {
            "if": "always",
            "fields": [
                ertms_field.Q_TEXTCONFIRM,
            ],
        },
        {
            "if": "Q_TEXTCONFIRM != 0",
            "fields": [
                ertms_field.Q_CONFTEXTDISPLAY,
                ertms_field.Q_TEXTREPORT,
            ],
        },
        {
            "if": "Q_TEXTREPORT == 1",
            "fields": [
                ertms_field.NID_TEXTMESSAGE,
                ertms_field.NID_C,
                ertms_field.NID_RBC,
            ],
        },

        # --------------------------------------------------------
        # Fixed text identifier
        # --------------------------------------------------------
        {
            "if": "always",
            "fields": [
                ertms_field.Q_TEXT,
            ],
        },
    ]

    allowed_contexts = {"BG","RBC"}

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_TEXTDISPLAY": {"scale_from": "Q_SCALE"},
    }

class Packet79_GeographicalPositionInformation(PacketSchema):
    """
    Packet 79 – Geographical Position Information
    Reference: Subset-026 §7.4.2.25

    This packet gives geographical location information
    for one or multiple references to the train.
    """

    nid_packet = 79
    name = "Geographical Position Information"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.Q_NEWCOUNTRY,
        ertms_field.NID_C,
        ertms_field.NID_BG,
        ertms_field.D_POSOFF,
        ertms_field.Q_MPOSITION,
        ertms_field.M_POSITION,
        ertms_field.N_ITER,
    ]

    # ------------------------------------------------------------
    # Loop N_ITER (k): additional geographical references
    # ------------------------------------------------------------
    loops = [
        {
            "count_field": "N_ITER",
            "fields": [
                ertms_field.Q_NEWCOUNTRY,
                ertms_field.NID_C,
                ertms_field.NID_BG,
                ertms_field.D_POSOFF,
                ertms_field.Q_MPOSITION,
                ertms_field.M_POSITION,
            ],
            "conditional_fields": {
                "Q_NEWCOUNTRY": [
                    ertms_field.NID_C,
                ],
            },
        }
    ]

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_POSOFF": {"scale_from": "Q_SCALE"},
    }

    allowed_contexts = {"BG","RBC"}

class Packet80_ModeProfile(PacketSchema):
    """
    Packet 80 – Mode profile
    Reference: Subset-026 §7.4.2.26

    Mode profile associated to a Movement Authority.
    """

    nid_packet = 80
    name = "Mode profile"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.D_MAMODE,
        ertms_field.M_MAMODE,
        ertms_field.V_MAMODE,
        ertms_field.L_MAMODE,
        ertms_field.L_ACKMAMODE,
        ertms_field.Q_MAMODE,
        ertms_field.N_ITER,
    ]

    # ------------------------------------------------------------
    # Loop N_ITER (k): additional mode profile sections
    # ------------------------------------------------------------
    loops = [
        {
            "count_field": "N_ITER",
            "fields": [
                ertms_field.D_MAMODE,
                ertms_field.M_MAMODE,
                ertms_field.V_MAMODE,
                ertms_field.L_MAMODE,
                ertms_field.L_ACKMAMODE,
                ertms_field.Q_MAMODE,
            ],
        }
    ]

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_MAMODE": {"scale_from": "Q_SCALE"},
        "L_MAMODE": {"scale_from": "Q_SCALE"},
        "L_ACKMAMODE": {"scale_from": "Q_SCALE"},
    }

class Packet88_LevelCrossingInformation(PacketSchema):
    """
    Packet 88 – Level Crossing information
    Reference: Subset-026 §7.4.2.26.1
    """

    nid_packet = 88
    name = "Level Crossing information"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.NID_LX,
        ertms_field.D_LX,
        ertms_field.L_LX,
        ertms_field.Q_LXSTATUS,
    ]

    # ------------------------------------------------------------
    # Ordered conditional blocks (STRICT ORDER)
    # ------------------------------------------------------------
    conditional_blocks = [
        {
            "if": "Q_LXSTATUS == 1",
            "fields": [
                ertms_field.V_LX,
                ertms_field.Q_STOPLX,
            ],
        },
        {
            "if": "Q_STOPLX == 1",
            "fields": [
                ertms_field.L_STOPLX,
            ],
        },
    ]

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_LX": {"scale_from": "Q_SCALE"},
        "L_LX": {"scale_from": "Q_SCALE"},
        "L_STOPLX": {"scale_from": "Q_SCALE"},
    }

class Packet90_TrackAheadFreeToLevel23Transition(PacketSchema):
    """
    Packet 90 – Track Ahead Free up to level 2/3 transition location
    Reference: Subset-026 §7.4.2.26.2
    """

    nid_packet = 90
    name = "Track Ahead Free to Level 2/3 Transition"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_NEWCOUNTRY,
        ertms_field.NID_C,
        ertms_field.NID_BG,
    ]

    # ------------------------------------------------------------
    # Conditional fields
    # ------------------------------------------------------------
    conditional_blocks = [
        {
            "if": "Q_NEWCOUNTRY == 1",
            "fields": [
                ertms_field.NID_C,
            ],
        }
    ]

    allowed_contexts = {"BG"}

class Packet131_RBCTransitionOrder(PacketSchema):
    """
    Packet 131 – RBC transition order
    Reference: Subset-026 §7.4.2.27

    Packet to order an RBC transition.
    """

    nid_packet = 131
    name = "RBC transition order"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.D_RBCTR,
        ertms_field.NID_C,
        ertms_field.NID_RBC,
        ertms_field.NID_RADIO,
        ertms_field.Q_SLEEPSESSION,
    ]

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_RBCTR": {"scale_from": "Q_SCALE"},
    }

    allowed_contexts = {"BG", "RBC"}

class Packet132_DangerForShuntingInformation(PacketSchema):
    """
    Packet 132 – Danger for Shunting information
    Reference: Subset-026 §7.4.2.28

    Transmission of the aspect of a shunting signal.
    """

    nid_packet = 132
    name = "Danger for Shunting information"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_ASPECT,
    ]

    allowed_contexts = {"BG"}

class Packet133_RadioInfillAreaInformation(PacketSchema):
    """
    Packet 133 – Radio infill area information
    Reference: Subset-026 §7.4.2.29

    This packet gives information related to a radio infill area.
    """

    nid_packet = 133
    name = "Radio infill area information"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.Q_RIU,
        ertms_field.NID_C,       # RIU country identifier
        ertms_field.NID_RIU,
        ertms_field.NID_RADIO,
        ertms_field.D_INFILL,
        ertms_field.NID_C,       # Country of next main signal BG
        ertms_field.NID_BG,
    ]

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_INFILL": {"scale_from": "Q_SCALE"},
    }

    allowed_contexts = {"BG"}

class Packet134_EOLMPacket(PacketSchema):
    """
    Packet 134 – EOLM Packet
    Reference: Subset-026 §7.4.2.30

    This packet announces a loop.
    """

    nid_packet = 134
    name = "EOLM Packet"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.NID_LOOP,
        ertms_field.D_LOOP,
        ertms_field.L_LOOP,
        ertms_field.Q_LOOPDIR,
        ertms_field.Q_SSCODE,
    ]

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_LOOP": {"scale_from": "Q_SCALE"},
        "L_LOOP": {"scale_from": "Q_SCALE"},
    }

    allowed_contexts = {"BG"}

class Packet135_StopShuntingOnDeskOpening(PacketSchema):
    """
    Packet 135 – Stop Shunting on desk opening
    Reference: Subset-026 §7.4.2.31

    Packet to stop shunting on desk opening.
    """

    nid_packet = 135
    name = "Stop Shunting on desk opening"

    # ------------------------------------------------------------
    # No fields AFTER the packet header
    # ------------------------------------------------------------
    fields = []

    allowed_contexts = {"BG"}

class Packet136_InfillLocationReference(PacketSchema):
    """
    Packet 136 – Infill location reference
    Reference: Subset-026 §7.4.2.32

    Defines the location reference for all data contained
    in the same radio message or balise/loop telegram
    respectively, following this packet.
    """

    nid_packet = 136
    name = "Infill location reference"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_NEWCOUNTRY,
        ertms_field.NID_C,
        ertms_field.NID_BG,
    ]

    # ------------------------------------------------------------
    # Conditional fields
    # ------------------------------------------------------------
    conditional_blocks = [
        {
            "if": "Q_NEWCOUNTRY == 1",
            "fields": [
                ertms_field.NID_C,
            ],
        }
    ]

    allowed_contexts = {"BG","RIU", "LOOP"}

class Packet137_StopInStaffResponsible(PacketSchema):
    """
    Packet 137 – Stop in Staff Responsible
    Reference: Subset-026 §7.4.2.33

    Information to stop a train in staff responsible.
    """

    nid_packet = 137
    name = "Stop in Staff Responsible"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SRSTOP,
    ]

    allowed_contexts = {"BG"}

class Packet138_ReversingAreaInformation(PacketSchema):
    """
    Packet 138 – Reversing area information
    Reference: Subset-026 §7.4.2.34

    Used to send start and length of reversing area
    to the on-board.
    """

    nid_packet = 138
    name = "Reversing area information"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.D_STARTREVERSE,
        ertms_field.L_REVERSEAREA,
    ]

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_STARTREVERSE": {"scale_from": "Q_SCALE"},
        "L_REVERSEAREA": {"scale_from": "Q_SCALE"},
    }

class Packet139_ReversingSupervisionInformation(PacketSchema):
    """
    Packet 139 – Reversing supervision information
    Reference: Subset-026 §7.4.2.35

    Used to send supervision parameters (distance to run, speed)
    of reversing area to the on-board.
    """

    nid_packet = 139
    name = "Reversing supervision information"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.D_REVERSE,
        ertms_field.V_REVERSE,
    ]

    # ------------------------------------------------------------
    # Semantic dependencies
    # ------------------------------------------------------------
    field_dependencies = {
        "D_REVERSE": {"scale_from": "Q_SCALE"},
    }

class Packet140_TrainRunningNumberFromRBC(PacketSchema):
    """
    Packet 140 – Train running number from RBC
    Reference: Subset-026 §7.4.2.36

    Train running number transmitted by the RBC.
    """

    nid_packet = 140
    name = "Train running number from RBC"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.NID_OPERATIONAL,
    ]

    allowed_contexts = {"RBC"}

class Packet141_DefaultGradientForTSR(PacketSchema):
    """
    Packet 141 – Default Gradient for Temporary Speed Restriction
    Reference: Subset-026 §7.4.2.37

    Defines a default gradient to be used for TSR supervision
    when no gradient profile (Packet 21) is available.
    """

    nid_packet = 141
    name = "Default gradient for TSR"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_GDIR,
        ertms_field.G_TSR,
    ]

    allowed_contexts = {"BG"}

class Packet143_SessionManagementWithNeighbouringRIU(PacketSchema):
    """
    Packet 143 – Session Management with neighbouring Radio Infill Unit
    Reference: Subset-026 §7.4.2.37.1

    Packet to give the identity and telephone number of the
    neighbouring Radio Infill Unit with which a session
    shall be established or terminated.
    """

    nid_packet = 143
    name = "Session Management with neighbouring RIU"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_RIU,
        ertms_field.NID_C,
        ertms_field.NID_RIU,
        ertms_field.NID_RADIO,
    ]

    allowed_contexts = {"RIU"}

class Packet145_InhibitionOfBaliseGroupMessageConsistencyReaction(PacketSchema):
    """
    Packet 145 – Inhibition of balise group message consistency reaction
    Reference: Subset-026 §7.4.2.37.2

    Indication to on-board that the balise group message
    consistency reaction (service brake command) can be
    inhibited for this balise group only.
    """

    nid_packet = 145
    name = "Inhibition of balise group message consistency reaction"

    # ------------------------------------------------------------
    # No fields AFTER the packet header
    # ------------------------------------------------------------
    fields = []

    allowed_contexts = {"BG"}

class Packet180_LSSMADisplayToggleOrder(PacketSchema):
    """
    Packet 180 – LSSMA display toggle order
    Reference: Subset-026 §7.4.2.37.3

    Used to toggle on/off the display of the
    Lowest Supervised Speed within the MA.
    """

    nid_packet = 180
    name = "LSSMA display toggle order"

    # ------------------------------------------------------------
    # Fields AFTER the packet header
    # ------------------------------------------------------------
    fields = [
        ertms_field.Q_LSSMA,
    ]

    # ------------------------------------------------------------
    # Conditional fields
    # ------------------------------------------------------------
    conditional_blocks = [
        {
            "if": "Q_LSSMA == 1",
            "fields": [
                ertms_field.T_LSSMA,
            ],
        }
    ]

class Packet181_GenericLSFunctionMarker(PacketSchema):
    """
    Packet 181 – Generic LS function marker
    Reference: Subset-026 §7.4.2.37.4

    Used to enable the generic toggling on/off
    of the display of the Lowest Supervised Speed
    within the MA.
    """

    nid_packet = 181
    name = "Generic LS function marker"

    # ------------------------------------------------------------
    # No fields AFTER the packet header
    # ------------------------------------------------------------
    fields = []

    allowed_contexts = {"BG"}

class Packet254_DefaultBaliseLoopOrRIUInformation(PacketSchema):
    """
    Packet 254 – Default balise, loop or RIU information
    Reference: Subset-026 §7.4.2.38

    Indication to on-board that balise telegram,
    loop message or RIU information contains default
    information due to a fault of the trackside equipment.
    """

    nid_packet = 254
    name = "Default balise, loop or RIU information"

    # ------------------------------------------------------------
    # No fields AFTER the packet header
    # ------------------------------------------------------------
    fields = []

    allowed_contexts = {"BG","LOOP","RIU"}

class Packet255_EndOfInformation(PacketSchema):
    """
    Packet 255 – End of Information
    Reference: Subset-026 §7.4.2.39

    This packet consists only of NID_PACKET with value 255 (1111 1111).
    It acts as a finish flag: the receiver will stop reading the
    remaining part of the message/telegram upon receiving this packet.
    """

    nid_packet = 255
    name = "End of Information"

    # ------------------------------------------------------------
    # Special packet: NO fields AFTER NID_PACKET
    # ------------------------------------------------------------
    fields = []

    allowed_contexts = {"BG","LOOP"}





# ------------------------------------------------------------
# Packet schema registry
# ------------------------------------------------------------

PACKET_SCHEMAS = {
    
    Packet0_VirtualBaliseCoverMarker.nid_packet: Packet0_VirtualBaliseCoverMarker,
    Packet2_SystemVersionOrder.nid_packet: Packet2_SystemVersionOrder,
    Packet3_NationalValues.nid_packet: Packet3_NationalValues,
    Packet5_Linking.nid_packet: Packet5_Linking,
    Packet6_VirtualBaliseCoverOrder.nid_packet: Packet6_VirtualBaliseCoverOrder,
    Packet12_Level1MovementAuthority.nid_packet: Packet12_Level1MovementAuthority,
    Packet15_MovementAuthority.nid_packet: Packet15_MovementAuthority,
    Packet13_StaffResponsibleDistanceInformation.nid_packet: Packet13_StaffResponsibleDistanceInformation,
    Packet16_RepositioningInformation.nid_packet: Packet16_RepositioningInformation,
    Packet21_GradientProfile.nid_packet: Packet21_GradientProfile,
    Packet27_InternationalStaticSpeedProfile.nid_packet: Packet27_InternationalStaticSpeedProfile,
    Packet39_TrackConditionChangeOfTractionSystem.nid_packet: Packet39_TrackConditionChangeOfTractionSystem,
    Packet40_TrackConditionChangeOfAllowedCurrentConsumption.nid_packet: Packet40_TrackConditionChangeOfAllowedCurrentConsumption,
    Packet41_LevelTransitionOrder.nid_packet: Packet41_LevelTransitionOrder,
    Packet42_SessionManagement.nid_packet: Packet42_SessionManagement,
    Packet44_DataUsedByExternalApplications.nid_packet: Packet44_DataUsedByExternalApplications,
    Packet45_RadioNetworkRegistration.nid_packet: Packet45_RadioNetworkRegistration,
    Packet46_ConditionalLevelTransitionOrder.nid_packet: Packet46_ConditionalLevelTransitionOrder,
    Packet49_ListOfBalisesForSHArea.nid_packet: Packet49_ListOfBalisesForSHArea,
    Packet51_AxleLoadSpeedProfile.nid_packet: Packet51_AxleLoadSpeedProfile,
    Packet52_PermittedBrakingDistanceInformation.nid_packet:Packet52_PermittedBrakingDistanceInformation,
    Packet57_MovementAuthorityRequestParameters.nid_packet:Packet57_MovementAuthorityRequestParameters,
    Packet58_PositionReportParameters.nid_packet:Packet58_PositionReportParameters,
    Packet63_ListofBalisesinSRAuthority.nid_packet: Packet63_ListofBalisesinSRAuthority,
    Packet64_InhibitionOfRevocableTSRs.nid_packet:Packet64_InhibitionOfRevocableTSRs,
    Packet65_TemporarySpeedRestriction.nid_packet: Packet65_TemporarySpeedRestriction,
    Packet66_TemporarySpeedRestrictionRevocation.nid_packet:Packet66_TemporarySpeedRestrictionRevocation,
    Packet67_TrackConditionBigMetalMasses.nid_packet:Packet67_TrackConditionBigMetalMasses,
    Packet68_TrackCondition.nid_packet: Packet68_TrackCondition,
    Packet69_TrackConditionStationPlatforms.nid_packet:Packet69_TrackConditionStationPlatforms,
    Packet70_RouteSuitabilityData.nid_packet: Packet70_RouteSuitabilityData,
    Packet71_AdhesionFactor.nid_packet: Packet71_AdhesionFactor,
    Packet72_PlainTextMessage.nid_packet: Packet72_PlainTextMessage,
    Packet76_FixedTextMessage.nid_packet: Packet76_FixedTextMessage,
    Packet79_GeographicalPositionInformation.nid_packet:Packet79_GeographicalPositionInformation,
    Packet80_ModeProfile.nid_packet: Packet80_ModeProfile,
    Packet88_LevelCrossingInformation.nid_packet:Packet88_LevelCrossingInformation,
    Packet90_TrackAheadFreeToLevel23Transition.nid_packet:Packet90_TrackAheadFreeToLevel23Transition,
    Packet131_RBCTransitionOrder.nid_packet:Packet131_RBCTransitionOrder,
    Packet132_DangerForShuntingInformation.nid_packet:Packet132_DangerForShuntingInformation,
    Packet133_RadioInfillAreaInformation.nid_packet:Packet133_RadioInfillAreaInformation,
    Packet134_EOLMPacket.nid_packet: Packet134_EOLMPacket,
    Packet135_StopShuntingOnDeskOpening.nid_packet:Packet135_StopShuntingOnDeskOpening,
    Packet136_InfillLocationReference.nid_packet:Packet136_InfillLocationReference,
    Packet137_StopInStaffResponsible.nid_packet:Packet137_StopInStaffResponsible,
    Packet138_ReversingAreaInformation.nid_packet:Packet138_ReversingAreaInformation,    
    Packet139_ReversingSupervisionInformation.nid_packet:Packet139_ReversingSupervisionInformation,
    Packet140_TrainRunningNumberFromRBC.nid_packet:Packet140_TrainRunningNumberFromRBC,
    Packet141_DefaultGradientForTSR.nid_packet:Packet141_DefaultGradientForTSR,
    Packet143_SessionManagementWithNeighbouringRIU.nid_packet:Packet143_SessionManagementWithNeighbouringRIU,
    Packet145_InhibitionOfBaliseGroupMessageConsistencyReaction.nid_packet:Packet145_InhibitionOfBaliseGroupMessageConsistencyReaction,
    Packet180_LSSMADisplayToggleOrder.nid_packet:Packet180_LSSMADisplayToggleOrder,
    Packet181_GenericLSFunctionMarker.nid_packet:Packet181_GenericLSFunctionMarker,
    Packet254_DefaultBaliseLoopOrRIUInformation.nid_packet:Packet254_DefaultBaliseLoopOrRIUInformation,
    Packet255_EndOfInformation.nid_packet: Packet255_EndOfInformation}


COMMON_OPTIONAL_PACKET_IDS = {
    3, 5, 39, 40, 51, 41, 42, 44, 45, 52, 57, 58, 64,
    65, 66, 68, 69, 70, 71, 72, 76, 79, 88, 131,
    138, 139, 140, 180,}




