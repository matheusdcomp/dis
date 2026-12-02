from typing import TypeVar, Generic, Any, List, Final
from abc import ABC, abstractmethod
import sys

T = TypeVar("T", bound=Comparavel)

class Comparavel(ABC):
  @abstractmethod
  def __lt__(self, outro:Comparavel) -> bool: 
    pass

  @abstractmethod
  def __gt__(self, outro:Comparavel) -> bool: 
    pass

  @abstractmethod
  def __eq__(self, outro:Comparavel) -> bool: 
    pass

  def __le__(self, outro:Comparavel) -> bool: 
    return self < outro or self == outro

  def __ge__(self, outro:Comparavel) -> bool: 
    return self > outro or self == outro

  def __ne__(self, outro:Comparavel) -> bool: 
    return not(self == outro)


class Pacote(Comparavel, Generic[T]):
  def __init__(self, conteudo: T, erro: str = None, status: bool = True):
    self.conteudo: T = conteudo
    self.erro: str = erro
    self.status: bool = status

  def __str__(self) -> str:
    if not self.status:
      return str(self.erro)
    return str(self.conteudo)

  def __lt__(self, other: Pacote[T]) -> bool:
    return self.conteudo < other.conteudo

  def __gt__(self, other: Pacote[T]) -> bool:
    return self.conteudo > other.conteudo

  def __eq__(self, other: Pacote[T]) -> bool:
    return self.conteudo == other.conteudo


class CasaVaziaException(Exception):
  def __init__(self):
    super().__init__("Esta casa não tem pacote para entregar.")


class CasaCheiaException(Exception):
  def __init__(self, s: str):
    super().__init__(f"Esta casa já tem um pacote: {s}")


class Casa:
  def __init__(self, pacote: Pacote[Any] = None):
    self.pacote: Pacote[Any] = pacote

  def get_pacote(self) -> Pacote[Any]:
    return self.pacote

  def set_pacote(self, pacote: Pacote[Any]) -> None:
    self.pacote = pacote

  def entregar(self) -> Pacote[Any]:
    if self.pacote is None:
      raise CasaVaziaException()
    p = self.pacote
    self.pacote = None
    return p

  def receber(self, p: Pacote[Any]) -> None:
    if self.pacote is not None:
      raise CasaCheiaException(str(self.pacote))
    self.pacote = p

  def __str__(self) -> str:
    if self.pacote is None:
      return "<VAZIA>"
    return str(self.pacote)


class Rua:
  
  Q: Final[int] = 10

  def __init__(self):
    self.casas: List[Casa] = []
    for i in range(self.Q):
      if i % 2 == 0:
        self.casas.append(Casa(Pacote[int](i)))
      else:
        self.casas.append(Casa())

  def mensagem(self, a: int, b: int) -> None:
    p: Pacote[Any] = None
    try:
      p = self.casas[a].entregar()
      self.casas[b].receber(p)
    except CasaVaziaException as e:
      print(e, file=sys.stderr)
      print("A mensagem não foi enviada.", file=sys.stderr)
    except CasaCheiaException as e:
      print(e, file=sys.stderr)
      print("A mensagem não foi enviada.", file=sys.stderr)
      self.casas[a].set_pacote(p)

  def print_rua(self) -> None:
    for i in range(self.Q):
      print(f"[{i}]: {self.casas[i]}")


def main() -> None:
  rua = Rua()
  while True:
    print("\n0 SAIR\n1 ENVIAR\n2 VER")
    op = int(input("\nOpção: "))
    match op:
      case 0:
        sys.exit(0)
      case 1:
        entrada = input("Informe o nro de quem vai enviar e quem vai receber: ")
        a, b = map(int, entrada.split())
        rua.mensagem(a, b)
      case 2:
        rua.print_rua()


if __name__ == "__main__":
  main()