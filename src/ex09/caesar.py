import sys


def shift_char(char, shift):
	if 'a' <= char <= 'z':
		return chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
	elif 'A' <= char <= 'Z':
		return chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
	else:
		return char


def process_text(text, shift):
	for ch in text:
		if 'а' <= ch <= 'я' or 'А' <= ch <= 'Я':
			raise Exception("The script does not support your language yet")
	result = ''
	for ch in text:
		result += shift_char(ch, shift)
	return result


if __name__ == '__main__':
	if len(sys.argv) != 4:
		raise Exception("Неверное количество аргументов")

	operation = sys.argv[1]
	text = sys.argv[2]
	try:
		shift_value = int(sys.argv[3])
	except ValueError:
		raise Exception("Сдвиг должен быть числом")

	if operation == 'encode':
		shift = shift_value
	elif operation == 'decode':
		shift = -shift_value
	else:
		raise Exception("Первый аргумент - encode или decode")

	result_text = process_text(text, shift)
	print(result_text)
