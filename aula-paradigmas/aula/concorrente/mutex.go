package main

import (
	"fmt"
	"sync"
)

// Contador guarda um valor compartilhado entre goroutines.
type Contador struct {
	valor int        // Dado que sera alterado de forma concorrente.
	mutex sync.Mutex // Mutex garante que apenas uma goroutine altere o valor por vez.
}

// Incrementar protege a secao critica com Lock e Unlock.
func (c *Contador) Incrementar() {
	c.mutex.Lock()         // Entra na secao critica.
	defer c.mutex.Unlock() // Libera o mutex mesmo se a funcao crescer no futuro.
	c.valor++
}

func main() {
	contador := Contador{}
	var wg sync.WaitGroup // WaitGroup aguarda todas as goroutines finalizarem.

	// Cria varias goroutines incrementando o mesmo contador compartilhado.
	for i := 0; i < 1000; i++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			contador.Incrementar()
		}()
	}

	wg.Wait()
	fmt.Println("Valor final do contador:", contador.valor)
}
