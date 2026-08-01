package main

import (
	"fmt"
	"time"
)

// enviarMensagem simula uma tarefa concorrente que demora algum tempo
// antes de publicar uma mensagem em um canal.
func enviarMensagem(canal chan string, mensagem string, atraso time.Duration) {
	time.Sleep(atraso) // Representa uma operacao demorada.
	canal <- mensagem  // Envia a mensagem para quem estiver lendo o canal.
}

func main() {
	// Canais sao usados para comunicacao segura entre goroutines.
	canalRapido := make(chan string)
	canalLento := make(chan string)

	// Cada chamada com "go" executa a funcao em paralelo ao fluxo principal.
	go enviarMensagem(canalRapido, "mensagem do canal rapido", 1*time.Second)
	go enviarMensagem(canalLento, "mensagem do canal lento", 2*time.Second)

	// select espera pelo primeiro canal que estiver pronto para leitura.
	for i := 0; i < 2; i++ {
		select {
		case mensagem := <-canalRapido:
			fmt.Println("Recebido:", mensagem)
		case mensagem := <-canalLento:
			fmt.Println("Recebido:", mensagem)
		}
	}
}
