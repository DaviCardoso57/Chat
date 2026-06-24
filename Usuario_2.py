from socket import*


serverName="localhost"
serverPort=57
clientSocket=socket(AF_INET, SOCK_DGRAM)


print("Wolf Chat seu aplicativo privado de conversas.")

while True:
    mensagem_U2=input("Mensagem:")
    clientSocket.sendto(mensagem_U2.encode(),(serverName, serverPort))
    para_U2, serverAddress2 = clientSocket.recvfrom(2048)
    recebido=para_U2.decode()
    print(recebido)
   

