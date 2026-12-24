dict = {
    "name":"anjum",
    "age": 18,
    "height" : 5.7,
    "weight": "46kg"
}
print(dict["name"]) # it will print the value
print(dict.get("name")) # it will also print value but if given key didnt exist it wont show any error
print(dict.get("name2")) # it will also print value but if given key didnt exist it wont show any error
print(dict.keys()) # it will print keys
print(dict.values()) # it will print values
print(dict.items()) # to print key value in pairs

for key,values in dict.items():
    print(key, "=", values)