# 🧠 The Mind - Multiplayer Card Game

A cooperative multiplayer card game inspired by _The Mind_, playable over a local network (LAN). Players must work together to play cards in ascending order without communication!

![The Mind Game](https://img.shields.io/badge/Players-2--4-blue) ![Platform](https://img.shields.io/badge/Platform-Web-green) ![Tech](https://img.shields.io/badge/Tech-FastAPI%20%2B%20React-purple)

## 🎮 Game Overview

**The Mind** is a cooperative card game where 2-4 players must collectively play cards numbered 1-100 in ascending order — without communicating or showing their hands!

### Core Rules

- **12 Levels** to complete for victory
- Each level, players receive cards equal to the level number (Level 1 = 1 card, Level 12 = 12 cards)
- **Lives**: Start with lives equal to number of players (max 6)
- **Shurikens**: Start with 1 (max 3), gain more every 3 levels
- If someone plays a higher card when another player has a lower card → lose 1 life
- Use shurikens (all players must agree) to discard everyone's lowest card

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Node.js 14+
- npm or yarn

### Installation

#### 1. Clone and Setup Backend

```bash
# Install Python dependencies
pip install -r requirements.txt
```

#### 2. Setup Frontend

```bash
# Navigate to client directory
cd client

# Install dependencies
npm install
```

### Running the Game

#### Step 1: Start the Server (Host)

```bash
# From project root directory
python server.py
```

The server will start on `http://localhost:8000`

**For LAN Play:** Find your local IP address:

- **Windows**: `ipconfig` (look for IPv4 Address)
- **Mac/Linux**: `ifconfig` or `ip addr` (look for inet)

#### Step 2: Start the Client (All Players)

```bash
# In a new terminal, navigate to client directory
cd client

# Start React app
npm start
```

This will open `http://localhost:3000` in your browser.

#### Step 3: Connect and Play

1. **Enter your name**
2. **Enter server address**:
   - Same computer as server: `localhost:8000`
   - Different computer (LAN): `192.168.x.x:8000` (replace with host's IP)
3. Click **Join Game**
4. Wait for all players (2-4) to connect
5. Click **Ready to Play**
6. When all players are ready, the game begins!

## 🎯 How to Play

### Objective

Complete all 12 levels by playing every card in ascending order without communication.

### Your Turn

1. **Look at your cards** - Only you can see them!
2. **Play your lowest card** when you feel the timing is right
3. **Use intuition** - No talking, gestures, or signals allowed!

### Shurikens

- When stuck, vote to use a shuriken
- **All players must agree** to use it
- Discards everyone's lowest card simultaneously
- Use wisely - they're limited!

### Win Condition

- Complete all 12 levels

### Lose Condition

- Run out of lives (playing cards in wrong order)

## 🏗️ Technical Architecture

### Backend (`server.py`)

- **FastAPI** with WebSocket support
- Manages game state, card deck, lives, and shurikens
- Validates card plays and handles level progression
- Real-time broadcasting to all connected clients

### Frontend (`client/src/`)

- **React** with modern hooks
- WebSocket client for real-time updates
- Beautiful gradient UI with animations
- Responsive design for desktop and mobile

### Communication Flow

```
Client (Browser) <--WebSocket--> Server (FastAPI)
     Player 1                          |
     Player 2                     Game State
     Player 3                          |
     Player 4                     Broadcast Updates
```

## 📁 Project Structure

```
themind/
├── server.py              # FastAPI backend server
├── requirements.txt       # Python dependencies
├── instructions.md        # Original project instructions
├── README.md             # This file
└── client/               # React frontend
    ├── package.json
    ├── public/
    │   └── index.html
    └── src/
        ├── index.js      # React entry point
        ├── index.css
        ├── App.js        # Main game component
        └── App.css       # Game styling
```

## 🎨 Features

- ✅ **Real-time multiplayer** with WebSocket
- ✅ **Beautiful modern UI** with gradients and animations
- ✅ **Lobby system** with ready-up functionality
- ✅ **Shuriken voting** - all players must agree
- ✅ **Live game log** showing all actions
- ✅ **Level progression** with automatic card dealing
- ✅ **Win/Loss screens** with play again option
- ✅ **Responsive design** for desktop and mobile
- ✅ **Error handling** for disconnections
- ✅ **Player status** showing card counts and votes

## 🔧 Configuration

### Change Server Port

Edit `server.py`:

```python
uvicorn.run(app, host="0.0.0.0", port=8000)  # Change 8000 to your port
```

### Change Client Port

Edit `client/package.json`:

```json
"scripts": {
  "start": "PORT=3001 react-scripts start"
}
```

## 🐛 Troubleshooting

### Can't Connect to Server

- Check firewall settings - allow port 8000
- Ensure server and client are on same network
- Verify IP address is correct with `ipconfig` or `ifconfig`

### WebSocket Connection Failed

- Make sure server is running first
- Check server address format: `hostname:port` (no http://)
- Try using IP address instead of hostname

### Game Not Starting

- Need minimum 2 players
- All players must click "Ready to Play"
- Check server console for errors

## 🎮 Gameplay Tips

1. **Start with patience** - Don't rush to play your cards
2. **Feel the rhythm** - Develop timing with your team
3. **Small numbers go first** - Generally play lower cards sooner
4. **Trust your instincts** - The game is about intuition
5. **Learn from mistakes** - Each failed attempt teaches timing
6. **Save shurikens** - Use them strategically in higher levels

## 🤝 Contributing

This is a learning project! Feel free to:

- Add new features (e.g., difficulty modes, statistics)
- Improve UI/UX
- Optimize game logic
- Add sound effects or animations

## 📝 License

This project is open source and available for educational purposes.

## 🎉 Credits

Inspired by the board game _The Mind_ by Wolfgang Warsch.

---

**Enjoy the game! May your team's minds be in sync!** 🧠✨

