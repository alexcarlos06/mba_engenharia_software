package main

import (
	"fmt"
	"time"
)

// trabalho representa uma tarefa independente que pode rodar ao mesmo tempo
// que outras tarefas.
func trabalho(nome string) {
	fmt.Println(nome, "iniciou")
	time.Sleep(2 * time.Second) // Simula processamento ou espera por I/O.
	fmt.Println(nome, "finalizou")
}

func main() {
	// A palavra-chave "go" cria uma goroutine, uma unidade leve de concorrencia.
	go trabalho("Goroutine 1")
	go trabalho("Goroutine 2")

	// Neste exemplo simples, o programa principal espera tempo suficiente
	// para as goroutines terminarem antes de encerrar.
	time.Sleep(3 * time.Second)
	fmt.Println("Todos os trabalhos concluidos.")
}
