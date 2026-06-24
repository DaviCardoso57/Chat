from socket import*


serverName="localhost"
serverPort=57
clientSocket = socket(AF_INET, SOCK_DGRAM)
print("Wolf Chat seu aplicativo privado de conversas.")

while True:
    mensagem_U1=input("Mensagem:")
    clientSocket.sendto(mensagem_U1.encode(),(serverName, serverPort))
    para_U1, serverAddress1 = clientSocket.recvfrom(2048)
    recebido=para_U1.decode()
    print(recebido)

 