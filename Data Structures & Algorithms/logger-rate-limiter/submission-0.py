class Logger:

    def __init__(self):
        self.msg_dict = {}
        

    def shouldPrintMessage(self, timestamp: int, message: str) -> bool:
        if message not in self.msg_dict:
            #case1 add msg to print
            self.msg_dict[message] = timestamp
            return True

        if timestamp - self.msg_dict[message] >=10:
            #case 2 update timestamp of message
            self.msg_dict[message] = timestamp
            return True

        else:
            return False

     #use hash map key msg, val time stamp
     #if message not map add it and return to print
     #if exist check timestamp >=10 print
     #else return false not print



# Your Logger object will be instantiated and called as such:
# obj = Logger()
# param_1 = obj.shouldPrintMessage(timestamp,message)
