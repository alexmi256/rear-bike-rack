"""Shared geometric specifications reverse-engineered from Highend Carbon Pannier Rack Carbon Rack schematics.

All schematic views (front, side, top, cargo-spec) share an exact scale of 4.8923 px/mm:
- Top stay + arch pivot outer width: 90.0 mm (74.0 mm arch boss span + 2 x 8.0 mm stay lugs)
- Pannier cross-tube lateral center spacing: 111.0 mm (Y = +/-55.5 mm)
- Pannier cross-tube outer end diameter: 16.0 mm, total fore-aft length: 80.0 mm
- Arch leg rake angle in assembled bike frame: 17.5 deg forward from vertical
- Crown top to lower direct-mount M5 eyelet along leg plane: 418.0 mm (u = +11.4 to -406.6 mm)
- Direct-mount inner dropout face spacing: 184.0 mm (Y = +/-92.0 mm)
- Top wishbone stay pivot-to-pivot span: 351.0 mm (362.0 mm front pivot to rear lug tip)
"""

# Assembled bike-frame orientation of the arch plane
ARCH_RAKE_DEG = 17.5

# Crown & top pivot bosses
ARCH_BOSS_SPAN = 74.0          # Y = +/-37.0 mm flat mating shoulders for top stay
STAY_OUTER_SPAN = 90.0         # Y = +/-45.0 mm across assembled top stay rear lugs
CROWN_TOP_U = 11.4             # mm above top pivot axis along leg-plane U

# Pannier cross-tube specs
PANNIER_U = -61.0              # mm below top pivot axis along leg-plane U
PANNIER_SPAN = 111.0           # mm center-to-center laterally (Y = +/-55.5 mm)
PANNIER_LEN = 80.0             # mm total fore-aft length along W
PANNIER_END_DIA = 16.0         # mm clamping cylinder OD at ends
PANNIER_SLEEVE_DIA = 20.6      # mm reinforced central sleeve OD through leg
PANNIER_SLEEVE_LEN = 46.0      # mm central sleeve length before 45-deg step to Ø16
PANNIER_BORE_DIA = 9.4         # mm concentric hollow through-bore (<10 mm for FDM)

# Lower pannier rub-bumper region along U
BUMPER_U_TOP = -228.0
BUMPER_U_BOT = -288.0
BUMPER_OFFSET = 1.4            # mm proud all around leg profile

# Direct-mount dropout foot specs
DROPOUT_INNER_SPAN = 184.0     # mm between inner flat faces (Y = +/-92.0 mm)
DROPOUT_FOOT_THICK = 10.5      # mm lateral thickness (Y = +/-92.0 to +/-102.5 mm)
DROPOUT_FOOT_CHORD = 18.0      # mm fore-aft width of foot
DROPOUT_LOWER_HOLE_U = -406.6  # mm from pivot axis (418.0 mm from CROWN_TOP_U = +11.4)
DROPOUT_UPPER_HOLE_U = -391.6  # mm from pivot axis (15.0 mm above lower hole)
DROPOUT_TIP_RADIUS = 9.0       # mm semicircular bottom nose around lower hole

# Top wishbone stay specs
STAY_PIVOT_SPAN = 351.0        # mm front seatpost clevis hole to rear arch pivot axis
STAY_HEIGHT = 16.0             # mm vertical blade depth
STAY_ARM_THICK = 6.5           # mm lateral thickness of carbon wishbone blades
STAY_LUG_THICK = 8.0           # mm rear eyelet thickness ((90 - 74) / 2)
STAY_FRONT_TONGUE_THICK = 8.0  # mm front seatpost clevis tongue lateral thickness
