import sys 
def echo(): 
    shout = "-s" in sys.argv 
    message = input("Please Enter Something: ")  # 保留最终统一文本 
    print(message.upper() if shout else message) 
if __name__ == "__main__": 
    echo()