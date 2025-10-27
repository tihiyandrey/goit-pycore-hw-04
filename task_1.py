def total_salary(path):
	total = 0
	count = 0

	try:
		with open(path) as file:
			lines = file.readlines()
			for line in lines:
				line = line.strip()
				if not line:
					continue

				parts = line.split(",", 1)
				if len(parts) != 2:
					continue

				_, salary_str = parts
				try:
					salary = int(salary_str)
				except ValueError:
					continue

				total += salary
				count += 1

	except FileNotFoundError:
		return 0, 0
	except OSError:
		return 0, 0

	if count == 0:
		return 0, 0

	average = int(total / count)
	return total, average

if __name__ == "__main__":
	total, average = total_salary("./files/salary.txt")
	print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
