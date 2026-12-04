from os import getenv
from dotenv import load_dotenv
import agente
import langchain_google_genai
load_dotenv()


class Tratamento_mensagem:
     def __init__(self, mensagem : str):

          # atributo privado
          self.__mensagem = mensagem


     def eVazio(self) -> bool:
          return True if len(self.__mensagem) == 0 else False

     def saoApenasNumeros(self) -> bool:
          return self.__mensagem.isdigit()

     def getMensagem(self) -> str:
          return self.__mensagem

     


class Tratamento_credenciais:

     def __init__(self):
          
          # atributo privado
          self.__chaveAPI = getenv("GOOGLE_API_KEY") 

     def chaveApiEstaVazia(self):
          return False if self.__chaveAPI else True
     

     def chaveApiInvalida(self):
          try:
               agente.meuAgente("teste")
               return False
               
          except  langchain_google_genai.chat_models.GoogleAuthenticationError as e:

               if "401" in str(e):
                    return True


