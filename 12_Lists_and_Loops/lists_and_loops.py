# Counting amino acids in the insulin sequence

preproInsulin = "malwmrllpllallalwgpdpaaafvnqhlcgshlvealylvcgergffytpktrreaedlqvgqvelgggpgagslqplalegslqkrgiveqcctsicslyqlenycn"
insulin = preproInsulin[24:54] + preproInsulin[89:110]

aminoAcids = ["A", "C", "D", "E", "F", "G", "H", "I", "K", "L",
              "M", "N", "P", "Q", "R", "S", "T", "V", "W", "Y"]

for aminoAcid in aminoAcids:
    count = insulin.upper().count(aminoAcid)
    print("{}: {}".format(aminoAcid, count))
