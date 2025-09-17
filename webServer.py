from socket import *
import sys

def webServer(port=13331):
  serverSocket = socket(AF_INET, SOCK_STREAM)
  
  # Prepare a server socket
  serverSocket.bind(("", port))
  # Fill in start
  serverSocket.listen(1)
  # Fill in end

  while True:
    # Establish the connection
    print('Ready to serve...')
    # Fill in start
    connectionSocket, addr = serverSocket.accept()
    # Fill in end
    
    try:
      # Fill in start
      message = connectionSocket.recv(1024).decode()
      # Fill in end

      filename = message.split()[1]
      
      # Fill in start
      f = open(filename[1:], "rb")
      # Fill in end

      # Fill in start
      status_line = b"HTTP/1.1 200 OK\r\n"
      headers = [
          b"Server: MySimpleServer\r\n",
          b"Connection: close\r\n",
          b"Content-Type: text/html; charset=UTF-8\r\n",
      ]
      outputdata = status_line + b"".join(headers) + b"\r\n"

      for chunk in f:
        outputdata += chunk
      f.close()

      connectionSocket.send(outputdata)
      # Fill in end

      connectionSocket.close()
      
    except IOError:
      # Fill in start
      body = b"<html><body><h1>404 Not Found</h1></body></html>\r\n"
      status_line = b"HTTP/1.1 404 Not Found\r\n"
      headers = [
          b"Server: MySimpleServer\r\n",
          b"Connection: close\r\n",
          b"Content-Type: text/html; charset=UTF-8\r\n",
      ]
      response = status_line + b"".join(headers) + b"\r\n" + body
      connectionSocket.send(response)
      connectionSocket.close()
      # Fill in end

if __name__ == "__main__":
  webServer(13331)


