#使用方法：将要分析的日志文件放在同一目录中，使用命令 python3 main.py log.txt

import sys
import os
import re
path=sys.argv[1]#读取命令行参数。0是main.py本身，1是后续的参数
real=r"\d+\.\d+\.\d+\.\d+\s[A-Z]+\s\S+\s\d+"#为log内的格式创造模板，用于判断格式是否正确
def justice(path):
    if os.path.exists(path):#如果存在
        if os.path.isfile(path):#是文件
            print("检测到文件")
            return 1
        elif os.path.isdir(path):
            print("检测到目录")
            return 0
    else:
        print("文件不存在")
        return -1
ip={}
statuscode={}
if justice(path)==1:#判断成功，文件存在
    with open(path,"r",encoding="utf-8") as f:
        for line in f:
            line=line.strip()#strip用来去掉开头结尾的空格、换行等，split是分割成列表。别搞混
            result=re.fullmatch(real,line)#匹配上正则模板
            if result:
                pass
            else:#格式错误
                continue
            this_ip=re.findall(r"\d+\.\d+\.\d+\.\d+",line)[0]
            ip[this_ip]=ip.get(this_ip,0)+1
            this_code=re.findall(r"\S\s(\d+)",line)[0]#提取状态码、ip等
            statuscode[this_code]=statuscode.get(this_code,0)+1
result_path=os.path.join(
os.path.dirname(os.path.abspath(path)),
    "result.txt"
)            #先获取path（log文件名）的绝对路径，dirname出来，再拼接一个result.txt
report=[]
report.append("========== Log Analysis ==========\n")
report.append("日志分析如下：\n")
for key,value in ip.items():
    report.append(f"{key}:{value}\n")
report.append("\n")
for key,value in statuscode.items():
    report.append(f"{key}:{value}\n")

with open(result_path,"w",encoding="utf-8") as f:
    f.writelines(report)
    
    


 
