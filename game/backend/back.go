package main

import (
	"database/sql"
	"encoding/json"
	"fmt"
	"log"
	"net/http"

	_ "github.com/mattn/go-sqlite3"
)

type PlayerScore struct {
	Name  string `json:"name"`
	Score int    `json:"score"`
}

var db *sql.DB

func main() {
	var err error
	db, err = sql.Open("sqlite3", "./game.db")
	if err != nil {
		log.Fatal(err)
	}
	defer db.Close()

	// criar tabelas se não existirem
	createTables()

	// endpoint para receber score
	http.HandleFunc("/add_score", addScoreHandler)

	fmt.Println("Servidor rodando em http://localhost:8080")
	log.Fatal(http.ListenAndServe(":8080", nil))
}

func createTables() {
	playersTable := `
    CREATE TABLE IF NOT EXISTS players (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL
    );`
	scoresTable := `
    CREATE TABLE IF NOT EXISTS scores (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        player_id INTEGER,
        score INTEGER,
        date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(player_id) REFERENCES players(id)
    );`
	db.Exec(playersTable)
	db.Exec(scoresTable)
}

func addScoreHandler(w http.ResponseWriter, r *http.Request) {
	if r.Method != "POST" {
		http.Error(w, "Apenas POST permitido", http.StatusMethodNotAllowed)
		return
	}

	var ps PlayerScore
	err := json.NewDecoder(r.Body).Decode(&ps)
	if err != nil {
		http.Error(w, "JSON inválido", http.StatusBadRequest)
		return
	}

	// inserir jogador ou pegar id se já existir
	var playerID int
	err = db.QueryRow("SELECT id FROM players WHERE name = ?", ps.Name).Scan(&playerID)
	if err == sql.ErrNoRows {
		res, _ := db.Exec("INSERT INTO players(name) VALUES(?)", ps.Name)
		id, _ := res.LastInsertId()
		playerID = int(id)
	}

	// inserir score
	_, err = db.Exec("INSERT INTO scores(player_id, score) VALUES(?, ?)", playerID, ps.Score)
	if err != nil {
		http.Error(w, "Erro ao salvar score", http.StatusInternalServerError)
		return
	}

	w.WriteHeader(http.StatusOK)
	fmt.Fprintf(w, "Score salvo com sucesso!")
}
