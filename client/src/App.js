import React, { useState, useEffect, useRef } from "react";
import "./App.css";

function App() {
  const [playerName, setPlayerName] = useState("");
  const [serverUrl, setServerUrl] = useState("localhost:8000");
  const [connected, setConnected] = useState(false);
  const [gameState, setGameState] = useState(null);
  const [messages, setMessages] = useState([]);
  const [ws, setWs] = useState(null);
  const [error, setError] = useState("");
  const messagesEndRef = useRef(null);

  // No need to scroll since messages are shown newest first
  useEffect(() => {
    // Messages array is already managed
  }, [messages]);

  const connect = () => {
    if (!playerName.trim()) {
      setError("Please enter your name");
      return;
    }

    // Clean up server URL - remove http://, https://, ws://, wss:// prefixes
    let cleanServerUrl = serverUrl.trim();
    cleanServerUrl = cleanServerUrl.replace(/^(https?:\/\/|wss?:\/\/)/, "");

    const wsUrl = `ws://${cleanServerUrl}/ws/${encodeURIComponent(
      playerName.trim()
    )}`;
    const websocket = new WebSocket(wsUrl);

    websocket.onopen = () => {
      console.log("Connected to server");
      setConnected(true);
      setError("");
      addMessage("Connected to server!", "success");
    };

    websocket.onmessage = (event) => {
      const data = JSON.parse(event.data);

      if (data.type === "game_state") {
        setGameState(data.data);
      } else if (data.type === "message") {
        addMessage(data.data.message, data.data.msg_type);
      } else if (data.type === "error") {
        setError(data.data.message);
        addMessage(data.data.message, "error");
      }
    };

    websocket.onerror = (error) => {
      console.error("WebSocket error:", error);
      setError("Connection error. Please check server address.");
    };

    websocket.onclose = () => {
      console.log("Disconnected from server");
      setConnected(false);
      addMessage("Disconnected from server", "error");
    };

    setWs(websocket);
  };

  const addMessage = (text, type = "info") => {
    setMessages((prev) => [
      ...prev,
      { text, type, time: new Date().toLocaleTimeString() },
    ]);
  };

  const sendAction = (action, data = {}) => {
    if (ws && ws.readyState === WebSocket.OPEN) {
      ws.send(JSON.stringify({ action, ...data }));
    }
  };

  const handleReady = () => {
    sendAction("ready");
  };

  const handlePlayCard = (card) => {
    sendAction("play_card", { card });
  };

  const handleShurikenVote = (vote) => {
    sendAction("vote_shuriken", { vote });
  };

  const handleNewGame = () => {
    sendAction("new_game");
  };

  const handleRestartVote = (vote) => {
    sendAction("vote_restart", { vote });
  };

  const handleLeave = () => {
    if (window.confirm("Are you sure you want to leave the game?")) {
      sendAction("leave");
      // Reset connection state
      setConnected(false);
      setGameState(null);
      if (ws) {
        ws.close();
      }
    }
  };

  if (!connected) {
    return (
      <div className="App">
        <div className="connect-screen">
          <div className="connect-box">
            <h1>🧠 The Mind</h1>
            <p className="subtitle">Cooperative Multiplayer Card Game</p>

            <div className="form-group">
              <label>Your Name</label>
              <input
                type="text"
                value={playerName}
                onChange={(e) => setPlayerName(e.target.value)}
                placeholder="Enter your name"
                onKeyPress={(e) => e.key === "Enter" && connect()}
              />
            </div>

            <div className="form-group">
              <label>Server Address</label>
              <input
                type="text"
                value={serverUrl}
                onChange={(e) => setServerUrl(e.target.value)}
                placeholder="localhost:8000 or 192.168.x.x:8000"
                onKeyPress={(e) => e.key === "Enter" && connect()}
              />
              <small
                style={{
                  color: "#666",
                  fontSize: "0.85em",
                  marginTop: "5px",
                  display: "block",
                }}
              >
                Format: hostname:port (no http://)
              </small>
            </div>

            {error && <div className="error-message">{error}</div>}

            <button className="btn btn-primary" onClick={connect}>
              Join Game
            </button>

            <div className="info-box">
              <h3>How to Play</h3>
              <ul>
                <li>2-4 players cooperative game</li>
                <li>Play cards in ascending order</li>
                <li>No communication allowed!</li>
                <li>Complete all 12 levels to win</li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    );
  }

  if (!gameState) {
    return (
      <div className="App">
        <div className="loading">Loading game state...</div>
      </div>
    );
  }

  const {
    player_cards,
    level,
    max_level,
    lives,
    max_lives,
    shurikens,
    max_shurikens,
    played_cards,
    game_started,
    game_over,
    victory,
    players,
    shuriken_voting,
    shuriken_votes_count,
    restart_voting,
    restart_votes_count,
  } = gameState;

  const currentPlayer = players?.find((p) => p.name === playerName);

  return (
    <div className="App">
      <div className="game-container">
        {/* Header */}
        <div className="game-header">
          <div className="header-left">
            <h1>🧠 The Mind</h1>
            <div className="level-indicator">
              Level {level} / {max_level || 12}
            </div>
          </div>

          <div className="header-center">
            <div className="stat-item">
              <span className="stat-label">❤️ Lives</span>
              <span className="stat-value">
                {lives} / {max_lives}
              </span>
            </div>
            <div className="stat-item">
              <span className="stat-label">⭐ Shurikens</span>
              <span className="stat-value">
                {shurikens} / {max_shurikens}
              </span>
            </div>
          </div>

          <div className="header-right">
            <div className="player-name">👤 {playerName}</div>
            <button className="btn btn-leave" onClick={handleLeave}>
              🚪 Leave
            </button>
          </div>
        </div>

        {/* Main Game Area */}
        <div className="game-main">
          {/* Left Sidebar - Players */}
          <div className="sidebar sidebar-left">
            <h3>Players ({players?.length})</h3>
            <div className="players-list">
              {players?.map((player) => (
                <div
                  key={player.name}
                  className={`player-card ${
                    player.name === playerName ? "current" : ""
                  }`}
                >
                  <div className="player-info">
                    <span className="player-name-text">{player.name}</span>
                    {player.ready && !game_started && (
                      <span className="ready-badge">✓ Ready</span>
                    )}
                  </div>
                  <div className="player-cards">
                    {player.card_count}{" "}
                    {player.card_count === 1 ? "card" : "cards"}
                  </div>
                  {player.shuriken_vote && (
                    <div className="vote-indicator">⭐ Voted</div>
                  )}
                </div>
              ))}
            </div>
          </div>

          {/* Center - Game Board */}
          <div className="game-board">
            {!game_started && !game_over && (
              <div className="lobby-screen">
                <h2>Waiting for Players</h2>
                <p>Minimum 2 players required</p>
                <p className="lobby-status">
                  {players?.length >= 2
                    ? `${players.filter((p) => p.ready).length} / ${
                        players.length
                      } players ready`
                    : `${players?.length} / 2 players minimum`}
                </p>
                {!currentPlayer?.ready && (
                  <button
                    className="btn btn-primary btn-large"
                    onClick={handleReady}
                  >
                    Ready to Play
                  </button>
                )}
                {currentPlayer?.ready && (
                  <div className="ready-message">
                    ✓ You're ready! Waiting for others...
                  </div>
                )}
              </div>
            )}

            {game_over && (
              <div className="game-over-screen">
                {victory ? (
                  <div className="victory">
                    <h2>🎉 Victory! 🎉</h2>
                    <p>
                      Congratulations! You completed all {max_level || 12}{" "}
                      levels!
                    </p>
                  </div>
                ) : (
                  <div className="defeat">
                    <h2>💔 Game Over</h2>
                    <p>You ran out of lives. Better luck next time!</p>
                    <p>
                      Reached Level {level} / {max_level || 12}
                    </p>
                  </div>
                )}
                <button
                  className="btn btn-primary btn-large"
                  onClick={handleNewGame}
                >
                  Play Again
                </button>
              </div>
            )}

            {game_started && !game_over && (
              <>
                <div className="played-cards-area">
                  <h3>Played Cards</h3>
                  <div className="played-cards">
                    {played_cards && played_cards.length > 0 ? (
                      played_cards.map((card, idx) => (
                        <div key={idx} className="card card-played">
                          {card}
                        </div>
                      ))
                    ) : (
                      <div className="empty-message">No cards played yet</div>
                    )}
                  </div>
                </div>

                {/* Your Hand */}
                <div className="your-hand">
                  <h3>Your Cards</h3>
                  {player_cards && player_cards.length > 0 ? (
                    <div className="hand-cards">
                      {player_cards.map((card) => (
                        <button
                          key={card}
                          className="card card-in-hand"
                          onClick={() => handlePlayCard(card)}
                        >
                          {card}
                        </button>
                      ))}
                    </div>
                  ) : (
                    <div className="empty-message">
                      Waiting for next level...
                    </div>
                  )}
                </div>

                {/* Shuriken Controls */}
                {shurikens > 0 &&
                  player_cards &&
                  player_cards.length > 0 &&
                  !restart_voting && (
                    <div className="shuriken-controls">
                      {!currentPlayer?.shuriken_vote ? (
                        <button
                          className="btn btn-shuriken"
                          onClick={() => handleShurikenVote(true)}
                        >
                          ⭐ Use Shuriken ({shurikens} available)
                        </button>
                      ) : (
                        <div className="shuriken-voting">
                          <p>
                            ⭐ Shuriken Vote: {shuriken_votes_count} /{" "}
                            {players.length}
                          </p>
                          <button
                            className="btn btn-secondary"
                            onClick={() => handleShurikenVote(false)}
                          >
                            Cancel Vote
                          </button>
                        </div>
                      )}
                      <p className="shuriken-hint">
                        All players must agree to use a shuriken
                      </p>
                    </div>
                  )}

                {/* Restart Game Controls */}
                {game_started && !game_over && (
                  <div className="restart-controls">
                    {!currentPlayer?.shuriken_vote ? (
                      <button
                        className="btn btn-restart"
                        onClick={() => handleRestartVote(true)}
                      >
                        🔄 Vote to Restart from Level 1
                      </button>
                    ) : (
                      <div className="restart-voting">
                        <p>
                          🔄 Restart Vote: {restart_votes_count || 0} /{" "}
                          {players.length}
                        </p>
                        <button
                          className="btn btn-secondary"
                          onClick={() => handleRestartVote(false)}
                        >
                          Cancel Vote
                        </button>
                      </div>
                    )}
                    <p className="restart-hint">
                      All players must agree to restart the game
                    </p>
                  </div>
                )}
              </>
            )}
          </div>

          {/* Right Sidebar - Game Log */}
          <div className="sidebar sidebar-right">
            <h3>Game Log</h3>
            <div className="messages-list">
              {messages
                .slice()
                .reverse()
                .slice(0, 15)
                .map((msg, idx) => (
                  <div
                    key={messages.length - idx}
                    className={`message message-${msg.type}`}
                  >
                    <span className="message-time">{msg.time}</span>
                    <span className="message-text">{msg.text}</span>
                  </div>
                ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;
