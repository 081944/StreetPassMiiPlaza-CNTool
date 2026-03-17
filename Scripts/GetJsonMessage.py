import json

#对源文件解码出来的json文件做进一步处理，提取出来其中的message信息，方便翻译使用，使用时要小心，防止错误覆盖
outputlist=""
#要提取的json文件
jsonPath = ""
#将json提取出来的内容存放到csv文件的路径
outputFolder = ""

filename=""

stepcount=0
namecount=1
splitfilepath=""

with open(jsonPath, 'r',encoding='utf-8') as file:
    json_data = json.load(file)
    for key, value in json_data.items():  # 遍历键值对
            if isinstance(value, dict) and 'message' in value:  # 检查是否是字典且包含message字段
                message = value['message']
                if message not in ["##", "", "nil"]:
                    message = message.replace("\r\n", " ")
                    #print(key,message)
                    txtoneline=key+","+ message+","+"\n"
                    #file.write(txtoneline + "\n")  # 每个字符串占一行
                    outputlist= outputlist + txtoneline
                    stepcount=stepcount+1
                    if stepcount==100:
                        #print("Out CSV File")
                        splitfilepath = outputFolder+filename+"_"+str(namecount)+".csv"
                        with open(splitfilepath, 'w', encoding='utf-8') as csvfile:
                            # 调用函数打印message
                            csvfile.write(outputlist)
                            stepcount=0
                            namecount=namecount+1
                            print(namecount)
                            outputlist=""
    splitfilepath = outputFolder+filename+"_"+str(namecount)+".csv"
    with open(splitfilepath, 'w', encoding='utf-8') as csvfile:
        # 调用函数打印message
        csvfile.write(outputlist)
        stepcount=0
        namecount=namecount+1
        print(namecount)
        outputlist=""
    

        