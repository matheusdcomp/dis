#include<stdio.h>
#include<stdlib.h>

//1. Crie o tipo elemento que possui os seguintes atributos: 
//nome (ponteiro para char) e numero (int).

typedef struct {
  char* nome;
  int numero;
} elemento;


//2. Crie uma função sem entrada chamada elemcad que cria um 
//elemento com alocação dinâmica, solicita do usuário os dados 
//dele e retorna o ponteiro para esse elemento.

elemento* elemcad() {
  elemento* e = (elemento*) calloc(1, sizeof(elemento));
  e->nome = (char*) calloc(50, sizeof(char));
  printf("Digite o nome: ");
  scanf("%s", e->nome); //fgets(e->nome, 50, stdin);
  printf("Digite o número: ");
  scanf("%d", &e->numero);
  return e;
}

//3. Crie uma função chamada elemread que recebe o nome (ponteiro 
//para char) de um arquivo e a quantidade (int) de elementos nele. 
//Essa função aloca um array de elementos dinamicamente, lê
//todos os elementos do arquivo e retorna o array de elementos.

elemento* elemread(char* na, int q) {

  FILE* a = fopen(na, "r");
  
  elemento* es = (elemento*) malloc(q * sizeof(elemento));

  for (int i = 0; i < q; i++) {
    es[i].nome = (char*) calloc(50, sizeof(char));
    int x = fscanf(a, "%s %d", es[i].nome, &es[i].numero);
    //if (x == EOF) break;
  }

  fclose(a);
  return es;
}

//4. Crie uma função sem retorno chamada elemwrite que recebe um 
//elemento e o nome (ponteiro para char) de um arquivo de texto. 
//Essa função grava o elemento no arquivo indicado.

void elemwrite(elemento e, char* na) {
  FILE* a = fopen(na, "a");
  fprintf(a,"%s %d\n", e.nome, e.numero);
  fclose(a);
}


//5. Crie a função main em que o usuário escolhe se quer: 
//(0) sair do programa; 
//(1) cadastrar um elemento e gravá-lo no arquivo; 
//ou (2) carregar todos os elementos do arquivo e imprimir na tela.
//O programa só encerra se o usuário quiser sair do programa.

void main() {

  int op, q = 0;
  char* arq = "revisaop3.txt"; 

  while(1) {

    printf("\n\n0 SAIR\n1 CADASTRAR\n2 VISUALIZAR\nOpcao: ");
    scanf("%d", &op);

    switch(op) {

      case 0:
        return;

      case 1:
        elemento* e = elemcad();
        elemwrite(*e, arq);
        q++;
        break;

      case 2:
        elemento* es = elemread(arq, q);
        for(int i = 0; i < q; i++)
          printf("\n%s %d", es[i].nome, es[i].numero);
    }
  }
}