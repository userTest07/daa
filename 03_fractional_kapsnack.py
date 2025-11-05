def fractional_knapsack():
  n = int(input("Enter number of items: "))

  weights = []
  values = []

  print("\nEnter weight and value for each item (separated by space):")
  for i in range(n):
    w, v = map(float, input(f"Item {i+1}: ").split())
    weights.append(w)
    values.append(v)

  capacity = float(input("Enter knapsack capacity: "))

  res = 0.0
  items = sorted(zip(weights, values), key=lambda x:x[1]/x[0], reverse=True)

  for weight, value in items:
    if capacity <= 0:
      break

    if weight <= capacity:
      res += value
      capacity -= weight
    else:
      res += capacity * (value /weight)
      capacity = 0

  print(f"\n Maximum value in knapsack = {res:.2f}")


if __name__ == "__main__":
  fractional_knapsack()