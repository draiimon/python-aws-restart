# Getting the insulin sequence from preproinsulin

preproInsulin = "malwmrllpllallalwgpdpaaafvnqhlcgshlvealylvcgergffytpktrreaedlqvgqvelgggpgagslqplalegslqkrgiveqcctsicslyqlenycn"

# Split the sequence into its parts
lsInsulin = preproInsulin[0:24]
bInsulin = preproInsulin[24:54]
cInsulin = preproInsulin[54:89]
aInsulin = preproInsulin[89:110]

insulin = bInsulin + aInsulin

print("Preproinsulin:", preproInsulin)
print("Preproinsulin length:", len(preproInsulin))
print("Insulin:", insulin)
print("Insulin length:", len(insulin))
