from socket import*
import time

serverPort=57
serverSocket = socket(AF_INET, SOCK_DGRAM)
serverSocket.bind(('', serverPort))
print("SERVIDOR CONECTADO")


while True:
    
    mensagem_U1, clientAddress1 = serverSocket.recvfrom(2048)
    print(mensagem_U1.decode())
    mensagem_U2, clientAddress2 = serverSocket.recvfrom(2048)
    print(mensagem_U2.decode())


    
    para_U1=mensagem_U2
    U1=serverSocket.sendto(para_U1, clientAddress1)

    para_U2=mensagem_U1
    U2=serverSocket.sendto(para_U2, clientAddress2)
    