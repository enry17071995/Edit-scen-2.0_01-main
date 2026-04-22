import ertms_field
import Track_to_Train_packets

"""
Base classes for ETCS Radio Message schemas v3.6.0.
These classes define ONLY the structure of radio messages,
not the bit-level encoding or value semantics.
"""

class RadioMessageSchema:
    """
    Base class for Radio Message schemas.

    Attributes:
        nid_message (int): Radio Message identifier
        name (str): Human-readable name
        fields (list): ETCS fields AFTER the common RM prefix
        optional_packets (list): Packet classes allowed for insertion UI
        field_dependencies (dict): Semantic relations between fields (e.g. Q_SCALE -> D_*)
    """
    nid_message: int
    name: str
    fields: list = []
    mandatory_packets: list = []
    optional_packets: list = []
    field_dependencies: dict = {}

RADIO_COMMON_PREFIX_FIELDS = [
    ertms_field.NID_MESSAGE,
    ertms_field.L_MESSAGE,
    ertms_field.T_TRAIN,
    ertms_field.M_ACK,
    ertms_field.NID_LRBG,
]

COMMON_OPTIONAL_PACKETS = [
    Track_to_Train_packets.PACKET_SCHEMAS[nid]
    for nid in Track_to_Train_packets.COMMON_OPTIONAL_PACKET_IDS
    if nid in Track_to_Train_packets.PACKET_SCHEMAS
]


class RM_2_SRAuthorisation(RadioMessageSchema):
    """
    Radio Message 2 – SR Authorisation
    Reference: Subset-026, §8.7.1
    """
    nid_message = 2
    name = "SR Authorisation"
    # ETCS fields AFTER the common RM prefix
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.D_SR,
    ]
    # Semantic dependencies between fields
    # D_SR is scaled according to Q_SCALE
    field_dependencies = {
        "D_SR": {
            "scale_from": ertms_field.Q_SCALE,
        }
    }
    # Optional packets allowed for insertion UI
    optional_packets = [
        Track_to_Train_packets.Packet63_ListofBalisesinSRAuthority
        ]


class RM_3_MovementAuthority(RadioMessageSchema):
    """
    Radio Message 3 - Movement Authority
    Reference: Subset-026, §8.7.2
    """
    nid_message = 3
    name = "Movement Authority"
    # RM 3 non ha campi ETCS propri dopo il prefisso comune
    fields = []
    # Packet OBBLIGATORI (devono esserci sempre)
    mandatory_packets = [
        Track_to_Train_packets.Packet15_MovementAuthority,
    ]
    # Packet opzionali ammessi (solo per inserimento UI)
    optional_packets = [
        Track_to_Train_packets.Packet21_GradientProfile,
        Track_to_Train_packets.Packet27_InternationalStaticSpeedProfile,
        Track_to_Train_packets.Packet49_ListOfBalisesForSHArea,
        Track_to_Train_packets.Packet80_ModeProfile,
        COMMON_OPTIONAL_PACKETS
    ]

class RM_6_RecognitionOfExitFromTripMode(RadioMessageSchema):
    """
    Radio Message 6 – Recognition of exit from TRIP mode
    Reference: Subset-026, §8.7.3
    """

    nid_message = 6
    name = "Recognition of exit from TRIP mode"

    # No ETCS fields after the common RM prefix
    fields = []

    # No optional packets allowed
    optional_packets = []

class RM_8_AcknowledgementOfTrainData(RadioMessageSchema):
    """
    Radio Message 8 – Acknowledgement of Train Data
    Reference: Subset-026, §8.7.4
    """

    nid_message = 8
    name = "Acknowledgement of Train Data"
    # ETCS fields AFTER the common RM prefix
    # T_TRAIN refers to the received Train Data message
    fields = [
        ertms_field.T_TRAIN,
    ]
    # No optional packets allowed
    optional_packets = []

class RM_9_RequestToShortenMA(RadioMessageSchema):
    """
    Radio Message 9 – Request to Shorten MA
    Reference: Subset-026, §8.7.5
    """

    nid_message = 9
    name = "Request to Shorten MA"

    # No ETCS fields after the common RM prefix
    fields = []

    # Mandatory packet:
    #   - Packet 15: Level 2/3 Movement Authority
    mandatory_packets = [
        Track_to_Train_packets.Packet15_MovementAuthority,
    ]

    # Optional packets (system / RBC dependent)
    optional_packets = [
        Track_to_Train_packets.Packet49_ListOfBalisesForSHArea,
        Track_to_Train_packets.Packet80_ModeProfile,
    ]

class RM_15_ConditionalEmergencyStop(RadioMessageSchema):
    """
    Radio Message 15 – Conditional Emergency Stop
    Reference: Subset-026, §8.7.6
    """
    nid_message = 15
    name = "Conditional Emergency Stop"
    # ETCS fields AFTER the common RM prefix
    fields = [
        ertms_field.NID_EM,
        ertms_field.Q_SCALE,
        ertms_field.D_REF,
        ertms_field.Q_DIR,
        ertms_field.D_EMERGENCYSTOP,
    ]
    # Semantic dependencies
    field_dependencies = {
        "D_REF": {
            "scale_from": ertms_field.Q_SCALE,
        },
        "D_EMERGENCYSTOP": {
            "scale_from": ertms_field.Q_SCALE,
        },
    }

    # No optional packets allowed
    optional_packets = []

class RM_16_UnconditionalEmergencyStop(RadioMessageSchema):
    """
    Radio Message 16 – Unconditional Emergency Stop
    Reference: Subset-026, §8.7.7
    """

    nid_message = 16
    name = "Unconditional Emergency Stop"

    # ETCS fields AFTER the common RM prefix
    fields = [
        ertms_field.NID_EM,
    ]

    # No optional packets allowed
    optional_packets = []

class RM_18_RevocationOfEmergencyStop(RadioMessageSchema):
    """
    Radio Message 18 – Revocation of Emergency Stop
    Reference: Subset-026, §8.7.8
    """

    nid_message = 18
    name = "Revocation of Emergency Stop"

    # ETCS fields AFTER the common RM prefix
    fields = [
        ertms_field.NID_EM,
    ]

    # No optional packets allowed
    optional_packets = []

class RM_24_GeneralMessage(RadioMessageSchema):
    """
    Radio Message 24 – General message
    Reference: Subset-026, §8.7.9
    """

    nid_message = 24
    name = "General message"

    # No ETCS fields after the common RM prefix
    fields = []

    # General Message can carry (almost) any Track-to-Train packet
    # The exact list is usually constrained by RBC / application logic,
    # not by the standard itself.
    optional_packets = [
        Track_to_Train_packets.Packet21_GradientProfile,
        Track_to_Train_packets.Packet27_InternationalStaticSpeedProfile,
        COMMON_OPTIONAL_PACKETS
    ]

class RM_27_SHRefused(RadioMessageSchema):
    """
    Radio Message 27 – SH Refused
    Reference: Subset-026, §8.7.10
    """

    nid_message = 27
    name = "SH Refused"

    # ETCS fields AFTER the common RM prefix
    # T_TRAIN = time stamp of the shunting request
    fields = [
        ertms_field.T_TRAIN,
    ]

    # No optional packets allowed
    optional_packets = []

class RM_28_SHAuthorised(RadioMessageSchema):
    """
    Radio Message 28 – SH Authorised
    Reference: Subset-026, §8.7.11

    NOTE:
    - The T_TRAIN field appears twice:
      * in the RM common prefix (time stamp of the radio message)
      * here in the body (time stamp of the shunting request)
    """

    nid_message = 28
    name = "SH Authorised"

    # ETCS fields AFTER the common RM prefix
    # This T_TRAIN refers to the shunting request timestamp
    fields = [
        ertms_field.T_TRAIN,
    ]

    # Optional packets (allowed by standard)
    # The exact subset is application / RBC dependent
    optional_packets = [
        Track_to_Train_packets.Packet3_NationalValues,
        Track_to_Train_packets.Packet44_DataUsedByExternalApplications,
        Track_to_Train_packets.Packet49_ListOfBalisesForSHArea,
    ]

class RM_32_RBCRIUSystemVersion(RadioMessageSchema):
    """
    Radio Message 32 – RBC/RIU System Version
    Reference: Subset-026, §8.7.12
    """

    nid_message = 32
    name = "RBC/RIU System Version"

    # ETCS fields AFTER the common RM prefix
    fields = [
        ertms_field.M_VERSION,
    ]

    # No optional packets allowed
    optional_packets = []

class RM_33_MAWithShiftedLocationReference(RadioMessageSchema):
    """
    Radio Message 33 – MA with Shifted Location Reference
    Reference: Subset-026, §8.7.13
    """
    nid_message = 33
    name = "MA with Shifted Location Reference"
    # ETCS fields AFTER the common RM prefix
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.D_REF,
    ]
    # Semantic dependencies
    field_dependencies = {
        "D_REF": {
            "scale_from": ertms_field.Q_SCALE,
        }
    }
    # Mandatory packet:
    #   - Packet 15: Level 2/3 Movement Authority
    mandatory_packets = [
        Track_to_Train_packets.Packet15_MovementAuthority,
    ]
    # Optional packets (system / RBC dependent)
    optional_packets = [
        Track_to_Train_packets.Packet21_GradientProfile,
        Track_to_Train_packets.Packet27_InternationalStaticSpeedProfile,
        Track_to_Train_packets.Packet49_ListOfBalisesForSHArea,
        Track_to_Train_packets.Packet80_ModeProfile,
        COMMON_OPTIONAL_PACKETS
    ]

class RM_34_TrackAheadFreeRequest(RadioMessageSchema):
    """
    Radio Message 34 – Track Ahead Free Request
    Reference: Subset-026, §8.7.14
    """
    nid_message = 34
    name = "Track Ahead Free Request"
    # ETCS fields AFTER the common RM prefix
    fields = [
        ertms_field.Q_SCALE,
        ertms_field.D_REF,
        ertms_field.Q_DIR,
        ertms_field.D_TAFDISPLAY,
        ertms_field.L_TAFDISPLAY,
    ]
    # Semantic dependencies
    field_dependencies = {
        "D_REF": {
            "scale_from": ertms_field.Q_SCALE,
        },
        "D_TAFDISPLAY": {
            "scale_from": ertms_field.Q_SCALE,
        },
        "L_TAFDISPLAY": {
            "scale_from": ertms_field.Q_SCALE,
        },
    }
    # No packets allowed in this message
    optional_packets = []

class RM_37_InfillMA(RadioMessageSchema):
    """
    Radio Message 37 – Infill MA
    Reference: Subset-026, §8.7.15
    """
    nid_message = 37
    name = "Infill MA"
    # No ETCS fields after the common RM prefix
    fields = []
    # Mandatory packets
    mandatory_packets = [
        Track_to_Train_packets.Packet136_InfillLocationReference,
        Track_to_Train_packets.Packet12_Level1MovementAuthority,
    ]
    # Optional packets (system / RBC dependent)
    optional_packets = [
        Track_to_Train_packets.Packet5_Linking, 
        Track_to_Train_packets.Packet21_GradientProfile,
        Track_to_Train_packets.Packet27_InternationalStaticSpeedProfile,
        Track_to_Train_packets.Packet39_TrackConditionChangeOfTractionSystem,
        Track_to_Train_packets.Packet40_TrackConditionChangeOfAllowedCurrentConsumption,
        Track_to_Train_packets.Packet41_LevelTransitionOrder,
        Track_to_Train_packets.Packet44_DataUsedByExternalApplications,
        Track_to_Train_packets.Packet49_ListOfBalisesForSHArea,
        Track_to_Train_packets.Packet51_AxleLoadSpeedProfile,
        Track_to_Train_packets.Packet52_PermittedBrakingDistanceInformation,
        Track_to_Train_packets.Packet65_TemporarySpeedRestriction,
        Track_to_Train_packets.Packet66_TemporarySpeedRestrictionRevocation,
        Track_to_Train_packets.Packet68_TrackCondition,
        Track_to_Train_packets.Packet69_TrackConditionStationPlatforms,
        Track_to_Train_packets.Packet70_RouteSuitabilityData,
        Track_to_Train_packets.Packet71_AdhesionFactor,
        Track_to_Train_packets.Packet80_ModeProfile,
        Track_to_Train_packets.Packet88_LevelCrossingInformation,
        Track_to_Train_packets.Packet138_ReversingAreaInformation,
        Track_to_Train_packets.Packet139_ReversingSupervisionInformation,
    ]

class RM_39_AcknowledgementOfTerminationOfCommunicationSession(RadioMessageSchema):
    """
    Radio Message 39 – Acknowledgement of termination of a communication session
    Reference: Subset-026, §8.7.17

    This message acknowledges the termination of a communication session.
    The field M_ACK in the common prefix is always set to 0.
    """

    nid_message = 39
    name = "Acknowledgement of termination of communication session"

    # No ETCS fields after the common RM prefix
    fields = []

    # No packets allowed
    optional_packets = []

class RM_40_TrainRejected(RadioMessageSchema):
    """
    Radio Message 40 – Train Rejected
    Reference: Subset-026, §8.7.18

    This message indicates that the train has been rejected by the RBC.
    """

    nid_message = 40
    name = "Train Rejected"

    # No ETCS fields after the common RM prefix
    fields = []

    # No packets allowed
    optional_packets = []

class RM_41_TrainAccepted(RadioMessageSchema):
    """
    Radio Message 41 – Train Accepted
    Reference: Subset-026, §8.7.19
    This message indicates that the train has been accepted by the RBC.
    """
    nid_message = 41
    name = "Train Accepted"
    # No ETCS fields after the common RM prefix
    fields = []
    # No packets allowed
    optional_packets = []

class RM_43_SoMPositionReportConfirmedByRBC(RadioMessageSchema):
    """
    Radio Message 43 – SoM position report confirmed by RBC
    Reference: Subset-026, §8.7.21
    This message confirms the reception and acceptance of the
    Start of Mission position report by the RBC.
    """
    nid_message = 43
    name = "SoM position report confirmed by RBC"
    # No ETCS fields after the common RM prefix
    fields = []
    # No packets allowed
    optional_packets = []

class RM_45_AssignmentOfCoordinateSystem(RadioMessageSchema):
    """
    Radio Message 45 – Assignment of coordinate system
    Reference: Subset-026, §8.7.22

    This message assigns the coordinate system orientation
    to be used by the on-board.
    """

    nid_message = 45
    name = "Assignment of coordinate system"

    # ETCS fields AFTER the common RM prefix
    fields = [
        ertms_field.Q_ORIENTATION,
    ]

    # No packets allowed
    optional_packets = []


RADIO_MESSAGE_SCHEMAS = {
    RM_2_SRAuthorisation.nid_message: RM_2_SRAuthorisation,
    RM_3_MovementAuthority.nid_message: RM_3_MovementAuthority,
    RM_6_RecognitionOfExitFromTripMode.nid_message: RM_6_RecognitionOfExitFromTripMode,
    RM_8_AcknowledgementOfTrainData.nid_message: RM_8_AcknowledgementOfTrainData,
    RM_9_RequestToShortenMA.nid_message: RM_9_RequestToShortenMA,
    RM_15_ConditionalEmergencyStop.nid_message: RM_15_ConditionalEmergencyStop,
    RM_16_UnconditionalEmergencyStop.nid_message: RM_16_UnconditionalEmergencyStop,
    RM_18_RevocationOfEmergencyStop.nid_message: RM_18_RevocationOfEmergencyStop,
    RM_24_GeneralMessage.nid_message: RM_24_GeneralMessage,
    RM_27_SHRefused.nid_message: RM_27_SHRefused,
    RM_28_SHAuthorised.nid_message: RM_28_SHAuthorised,
    RM_32_RBCRIUSystemVersion.nid_message: RM_32_RBCRIUSystemVersion,
    RM_33_MAWithShiftedLocationReference.nid_message: RM_33_MAWithShiftedLocationReference,    
    RM_34_TrackAheadFreeRequest.nid_message: RM_34_TrackAheadFreeRequest,
    RM_37_InfillMA.nid_message: RM_37_InfillMA,
    RM_39_AcknowledgementOfTerminationOfCommunicationSession.nid_message:RM_39_AcknowledgementOfTerminationOfCommunicationSession,
    RM_40_TrainRejected.nid_message:RM_40_TrainRejected,
    RM_41_TrainAccepted.nid_message: RM_41_TrainAccepted,
    RM_43_SoMPositionReportConfirmedByRBC.nid_message:RM_43_SoMPositionReportConfirmedByRBC,    
    RM_45_AssignmentOfCoordinateSystem.nid_message:RM_45_AssignmentOfCoordinateSystem,
}