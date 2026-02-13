
#! /usr/bin/env python3

from socket import *
serverName = '127.0.0.1'
serverPort = 12000
clientSocket = socket(AF_INET,SOCK_STREAM)
clientSocket.connect((serverName, serverPort))
sentence = ""
while sentence != "exit":
    sentence = input('Input lowercase sentence: ')
    clientSocket.send(sentence.encode())
    modifiedSentence = clientSocket.recv(1024).decode()
    print('From Server:', modifiedSentence)
clientSocket.close()