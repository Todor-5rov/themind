# 🕹️ Multiplayer Card Game — “The Mind” Clone (LAN Version)

## 🎯 Game Concept
Create a **multiplayer cooperative card game** inspired by *The Mind*, playable over a **local network (LAN)**.  
One player hosts the game on **localhost**, and up to **4 players** can join by connecting via IP address.

---

## 👥 Players
- Supports **2 to 4 players**.  
- One player acts as the **host/server**.  
- Other players connect as **clients**.

---

## 🃏 Game Rules

### Deck
- Cards are numbered **1 to 100** (unique values).  
- There are **12 levels** in total.  
- At the start of each level, every player receives **N cards**, where `N = current level number`.  
- Cards are distributed randomly from the deck.  

### Lives & Shurikens
- Maximum of **6 lives** total.  
- Starting **lives = number of players**.  
- Starting **shurikens = 1**, with a maximum of **3**.  
- If all players agree to use a **shuriken**, everyone discards their **lowest card** simultaneously.

### Objective
Players must **collectively play all their cards in ascending order** — without communicating or revealing their hands.

### Core Mechanic
- Each player can choose to **play their lowest card** at any time.  
- If a player plays a card that’s **higher than a card** still in another player’s hand (i.e., someone else had a lower card), the team **loses one life**.  
- The round (level) continues until:
  - All cards are played correctly → **next level begins**.
  - **Lives reach 0** → **game over**.
  - **All 12 levels are cleared** → **victory!**

---

## 💻 Technical Requirements

### Architecture
- Use **Python** (or Node.js if preferred) with **socket-based networking** (e.g., `socket`, `asyncio`, or `websockets`).  
- **Server responsibilities:**
  - Manage player connections.
  - Control game state (deck, lives, level, shurikens).
  - Validate card plays and handle progression.  
- **Client responsibilities:**
  - Show player’s cards privately.
  - Allow user actions: *play card*, *vote to use shuriken*.
  - Display global game state (lives, shurikens, played cards, level progress).

---

## 🧩 Game Flow

1. **Lobby System**
   - Host starts the server.  
   - Other players join by entering the host’s IP address and port.  
   - Game starts when all players are ready.

2. **Gameplay**
   - Each player sees their own cards only.  
   - Players can press a button to:
     - Play their lowest card.
     - Request to use a shuriken.  
   - When a card is played:
     - If correct (in ascending order): continue.
     - If incorrect: lose one life.  
   - When a shuriken is used (if all agree):
     - Each player discards their lowest card.  

3. **Level Progression**
   - After a successful level, all played cards reset.
   - Players receive one more card for the next level.  

4. **Game End**
   - **Win:** All 12 levels are cleared.
   - **Lose:** Lives reach zero.

---

## 🎨 User Interface Options

### Option A — Terminal Version
- Implement using `curses`, `rich`, or `textual` for a clean TUI.
- Display:
  - Player’s cards.
  - Number of lives, shurikens, and level.
  - Played cards list.
  - Prompts for actions (Play / Shuriken / Ready).

### Option B — Web Version
- Backend: **FastAPI** or **Node.js (Express)** with **WebSockets** for real-time sync.
- Frontend: **React** or **Next.js**.
- Each player joins a game lobby by entering their name and IP of host.
- Use a simple modern UI for cards and shared state.

---

## ⚙️ Features to Include

- [x] Server that manages state (deck, lives, shurikens, level, card plays).  
- [x] Client UI that shows player’s hand and global info.  
- [x] Real-time updates for card plays and votes.  
- [x] Shuriken consensus mechanic (all players must agree).  
- [x] Error handling for invalid plays or disconnects.  
- [x] Lobby with ready-up system before starting the game.  
- [x] Endgame screen (Win / Lose).  
- [x] Optional: Restart or New Game feature.  

---

## 🧠 Logic Summary

| Feature | Description |
|----------|--------------|
| **Cards** | Numbers 1–100 shuffled each level |
| **Lives** | Start = player count, max = 6 |
| **Shurikens** | Start = 1, max = 3 |
| **Levels** | 12 total; level number = cards per player |
| **Goal** | Play cards in increasing order |
| **Failure Condition** | Play higher card when someone has lower → lose 1 life |
| **Victory Condition** | Complete all 12 levels |

---

## 🧪 Example Run

### Level 1 (2 players)
- Player A: [27]  
- Player B: [35]  
→ Player A plays 27 → OK  
→ Player B plays 35 → Level complete  

### Level 2 (3 players)
- Player A: [11, 62]  
- Player B: [28, 70]  
- Player C: [32, 45]  
→ Correct play order: 11 → 28 → 32 → 45 → 62 → 70

If someone plays 45 before 32, lose 1 life.

---

## 🧩 Deliverables

### Files
- `server.py` — Game host logic (deck, state, sockets, broadcast).  
- `client.py` — Player interface (UI, input, sync with server).  
- `requirements.txt` — Python dependencies.  

### Run Instructions
```bash
# Start the server
python server.py

# Join as a player
python client.py --host 192.168.x.x --name Player1
