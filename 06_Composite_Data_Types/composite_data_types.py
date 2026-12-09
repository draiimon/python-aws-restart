# Reading car information from a CSV file

import csv
import copy

myVehicle = {
    "vin": "",
    "make": "",
    "model": "",
    "year": 0,
    "range": 0,
    "price": 0
}

myVehicleList = []

with open("car_fleet.csv", "r") as csvFile:
    csvReader = csv.reader(csvFile)
    next(csvReader)

    for row in csvReader:
        vehicle = copy.deepcopy(myVehicle)
        vehicle["vin"] = row[0].strip()
        vehicle["make"] = row[1].strip()
        vehicle["model"] = row[2].strip()
        vehicle["year"] = int(row[3])
        vehicle["range"] = int(row[4])
        vehicle["price"] = int(row[5])
        myVehicleList.append(vehicle)

for vehicle in myVehicleList:
    for key, value in vehicle.items():
        print("{} : {}".format(key, value))
    print("----------------")
