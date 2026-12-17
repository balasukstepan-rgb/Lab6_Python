#вивести де популяція більше280000
cities = {
    "Rome": {
        "Country": "Italy",
        "Population": "2868000",
        "Fact": "Rome is one of the oldest cities in the world, the capital of Ancient Rome. Therefore, Rome is often called the \"eternal city\"."
    },
    "Canberra": {
        "Country": "Australia",
        "Population": "381448",
        "Fact": "The design of Canberra was based on the concept of a garden city, which includes significant areas of natural vegetation, which earned for Canberra the title of \"bush capital\" (translated from the English \"forest capital\")."
    },
    "Toronto": {
        "Country": "Canada",
        "Population": "2503281",
        "Fact": "In the world of professional sports, the city is the most famous hockey team of Toronto Maple Leafs. The city holds the nickname of the \"hockey universe center\"."
    }
}

for city in cities:
    peop = int(cities[city]["Population"])
    if peop > 580000:
        print(city + ":")
        print("  Country: " + cities[city]["Country"])
        print("  Population: " + cities[city]["Population"]+" people")
        print("  Fact: " + cities[city]["Fact"])
        print("\n")
