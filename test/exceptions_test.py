from src import exceptions
from dotenv import load_dotenv


def test_mensagemUsuario():
   assert exceptions.Tratamento_mensagem("teste").eVazio() == False
   assert exceptions.Tratamento_mensagem("").eVazio() == True
   assert exceptions.Tratamento_mensagem("teste").saoApenasNumeros() == False
   assert exceptions.Tratamento_mensagem("teste124").saoApenasNumeros() == False
   assert exceptions.Tratamento_mensagem("124").saoApenasNumeros() == True



def test_credenciais():
     assert exceptions.Tratamento_credenciais().chaveApiEstaVazia() == False
     assert exceptions.Tratamento_credenciais().chaveApiInvalida() == False



