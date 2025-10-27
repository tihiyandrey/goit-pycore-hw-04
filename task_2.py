def get_cats_info(path):
  cats = []

  try:
    with open(path) as file:
      for raw in file:
        line = raw.strip()
        if not line:
          continue

        parts = line.split(",", 2)
        if len(parts) != 3:
          continue

        cat_id, name, age = parts
        cats.append({
          "id": cat_id,
          "name": name,
          "age": age
        })

  except FileNotFoundError:
    print(f"Файл '{path}' не знайдено.")
  except OSError as e:
    print(f"Помилка при роботі з файлом: {e}")

  return cats

if __name__ == "__main__":
  cats_info = get_cats_info("./files/cats.txt")
  print(cats_info)