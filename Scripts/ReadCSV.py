import csv
import json

#将翻译好的csv文件的内容反向写回到源json文件中，使用时要小心，防止错误覆盖
#csv文件的路径
CSVPath =  ""
#要还原回去的json文件路径
jsonPath = ""



# 打开 CSV 文件
with open(CSVPath, mode='r', newline='', encoding='utf-8') as file:
    readercsv = csv.reader(file)
    with open(jsonPath, 'r', encoding='utf-8') as jsonfile:
        jsondata = json.load(jsonfile)
    
        # 遍历每一行
        for row in readercsv:
            print(row[2])
            # 查找并修改嵌套字典中的元素
            if row[0] in jsondata and "message" in jsondata[row[0]]:
                jsondata[row[0]]["message"] = row[2]

        # 将修改后的数据写回文件
        with open(jsonPath, 'w', encoding='utf-8') as file:
            json.dump(jsondata, file, indent=4, ensure_ascii=False)