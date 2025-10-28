person = "dave"
coins = 3

print("\n" + person + " has " + str(coins) + " coind left.")

message = "\n%s has %s coins left." % (person, coins)
print(message)

message = "\n{} has {} coins left.".format(person, coins)
print(message)

message = "\n{1} has {0} coins left.".format(coins, person)
print(message)

message = "\n{person} has {coins} coins left.".format(coins=coins, person=person)
print(message)

player ={ 'person': 'dave', 'coins': 3}

message = "\n{person} has {coins} coins left.".format(**player)
print(message)


# f-strings! this is the way

massage = f"\n{person} has {coins} coins left."
print(massage)

massage = f"\n{person} has {2*5} coins left."
print(massage)

massage = f"\n{person.lower()} has {2*5} coins left."
print(massage)

massage = f"\n{player['person']} has {2*5} coins left."
print(massage)

#formatting

num = 10
print(f"\n2.25 times {num} is {2.25 * num:.2f}\n")


for num in range(1,11):
    print(f"2.25 times {num} is {2.25 * num:.2f}")

for num in range(1,11):
    print(f"{num} divided by 4.2 is {num / 4.52:.2%}")