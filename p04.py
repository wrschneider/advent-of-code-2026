sample_barcodes = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???""".split("\n")

example2 = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r""".split("\n")

def shortest_instr(barcode):
    for period in range(1, len(barcode) + 1):
        candidate = ["?"] * period
        found = True
        for i in range(len(barcode)):
            if barcode[i] == "?": continue
            if candidate[i % period] != "?" and candidate[i % period] != barcode[i]:
                found = False
                break
            candidate[i % period] = barcode[i]
        if found:
            return "".join(candidate)
    raise Exception("should not get here")

print("samples")
for bc in sample_barcodes:
    print(shortest_instr(bc))

print(sum(len(shortest_instr(bc)) for bc in sample_barcodes))

long_bc = "".join(example2)
inst = shortest_instr(long_bc)
print(inst, len(inst))

with open("p04.txt") as f:
    barcodes = f.read().splitlines()

print("final output")
output = sum(len(shortest_instr(bc)) for bc in barcodes)
print(output)

long_bc = "".join(barcodes)
inst = shortest_instr(long_bc)

print(len(inst))