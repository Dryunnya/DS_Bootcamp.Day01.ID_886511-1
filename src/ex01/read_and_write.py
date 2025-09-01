def openning(file_csv, file_tsv):
	with open(file_csv, "r", encoding="utf-8") as f_csv:
		with open(file_tsv, "w", encoding="utf-8") as f_tsv:
			for lines in f_csv.readlines():
				line = lines.replace('","', '"\t"').replace('",', '"\t').replace(',"', '\t"').replace("false,",
																									  "false\t").replace(
					"true,", "true\t")

				f_tsv.write(line)


if __name__ == '__main__':
	openning("ds.csv", "ds.tsv")
