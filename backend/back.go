package main

import (
	"fmt"
)

// Função que calcula a média de um array de notas
func calcularMedia(notas [4]float64) float64 {
	var soma float64 = 0
	for _, nota := range notas {
		soma += nota
	}
	return soma / float64(len(notas))
}

// Função que retorna a situação do aluno com base na média
func verificarSituacao(media float64) string {
	if media >= 7 {
		return "Aprovado"
	} else if media >= 5 {
		return "Recuperação"
	} else {
		return "Reprovado"
	}
}

func main() {
	// Array com 4 notas
	var notasAluno = [4]float64{7.5, 8.0, 6.0, 5.5}

	// Calculando a média
	media := calcularMedia(notasAluno)

	// Verificando situação
	situacao := verificarSituacao(media)

	// Exibindo resultados
	fmt.Println("Notas do aluno:", notasAluno)
	fmt.Printf("Média: %.2f\n", media)
	fmt.Println("Situação:", situacao)
}
