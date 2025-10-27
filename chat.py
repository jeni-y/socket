import socket
from threading import Thread

Host="localhost"
Port=3030
en="utf-8"
buf=1024
client_list=[]
thread=0

class thredd(Thread):
      
      def __init__(self,client,addr):
           Thread.__init__(self)
           self.client=client
           self.addr=addr
      def run(self):
          while True:
                try:
                    message=self.client.recv(buf).decode(en).strip()
                    if message:
                        if message=="quit":
                            client_list.remove((self.client, self.addr))
                            self.client.close()
                            print(f"Client {self.addr} disconnected.")
                            break
                        else:
                             print(f"{self.addr}: {message}")
                             for i,j in client_list:
                                  if j!=self.addr:
                                      try:
                                          i.sendall(f"{self.addr}: {message}".encode(en) + b"\n")
                                      except:
                                          pass
                                
                            
                except :
                     break          
                
class thredd2(Thread):
      
      def __init__(self):
           Thread.__init__(self)
           
      def run(self):
          while True:
                try:
                    a=input("Server: ")
                    if a:
                       data = a.encode(en) + b"\n"
                       for i in client_list:
                           try:
                               i.sendall(data).flush()
                           except:
                               pass
                except:
                    break


s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
s.bind((Host,Port))
s.listen()
print("Server is running ---------/")
#thredd2().start()
thread=0
while True:
    client,addr=s.accept()
    print("Connection from {}:{}".format(addr[0], addr[1]))
    client.sendall("---Welcome to chat Room---".encode(en) + b"\n")
    thread+=1
    print(f"clients joined so far: {thread}")
    client_list.append((client,addr))
    t1=thredd(client,addr)
    t1.start()