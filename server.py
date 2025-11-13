"""
The Mind - Multiplayer Card Game Server
FastAPI backend with WebSocket support for real-time multiplayer gameplay
"""

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from typing import Dict, List, Optional
import asyncio
import json
import random
import uvicorn
from datetime import datetime

app = FastAPI(title="The Mind Game Server")

# CORS middleware to allow frontend connections
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Player:
    """Represents a player in the game"""
    def __init__(self, name: str, websocket: WebSocket):
        self.name = name
        self.websocket = websocket
        self.cards: List[int] = []
        self.ready = False
        self.shuriken_vote = False


class GameState:
    """Manages the entire game state"""
    def __init__(self):
        self.players: Dict[str, Player] = {}
        self.level = 1
        self.lives = 0
        self.max_lives = 6
        self.shurikens = 1
        self.max_shurikens = 3
        self.played_cards: List[int] = []
        self.deck: List[int] = []
        self.game_started = False
        self.game_over = False
        self.victory = False
        self.shuriken_votes: Dict[str, bool] = {}
        self.restart_votes: Dict[str, bool] = {}
        self.last_played_by: Optional[str] = None
        self.max_level = 12  # Default, will be set based on player count
        
    def reset(self):
        """Reset game state for a new game"""
        self.level = 1
        self.lives = len(self.players)
        self.shurikens = 1
        self.played_cards = []
        self.game_started = False
        self.game_over = False
        self.victory = False
        self.shuriken_votes = {}
        self.restart_votes = {}
        self.set_max_level()
        for player in self.players.values():
            player.ready = False
            player.cards = []
            player.shuriken_vote = False
    
    def set_max_level(self):
        """Set maximum level based on number of players"""
        player_count = len(self.players)
        if player_count == 2:
            self.max_level = 12
        elif player_count == 3:
            self.max_level = 10
        elif player_count == 4:
            self.max_level = 8
        else:
            self.max_level = 12  # Default
        
    def start_game(self):
        """Initialize the game"""
        self.game_started = True
        self.lives = len(self.players)
        self.level = 1
        self.shurikens = 1
        self.played_cards = []
        self.game_over = False
        self.victory = False
        self.restart_votes = {}
        self.set_max_level()
        self.deal_cards()
    
    def deal_cards(self):
        """Deal cards for the current level"""
        # Create and shuffle deck
        self.deck = list(range(1, 101))
        random.shuffle(self.deck)
        
        # Clear played cards
        self.played_cards = []
        self.shuriken_votes = {}
        
        # Deal cards to each player (level number = cards per player)
        for player in self.players.values():
            player.cards = sorted([self.deck.pop() for _ in range(self.level)])
            player.shuriken_vote = False
    
    def play_card(self, player_name: str, card: int) -> dict:
        """
        Process a card play
        Returns: dict with 'success', 'message', and optional 'lost_life'
        """
        player = self.players.get(player_name)
        if not player or card not in player.cards:
            return {"success": False, "message": "Invalid card or player"}
        
        # Check if any player has a lower card
        lost_life = False
        discarded_cards = []
        
        for other_player in self.players.values():
            for other_card in other_player.cards:
                if other_card < card:
                    lost_life = True
                    discarded_cards.append((other_player.name, other_card))
        
        # Remove card from player's hand
        player.cards.remove(card)
        self.played_cards.append(card)
        self.last_played_by = player_name
        
        # Handle life loss and discard lower cards
        if lost_life:
            # Remove all lower cards from other players' hands
            for other_player_name, discarded_card in discarded_cards:
                other_player = self.players[other_player_name]
                if discarded_card in other_player.cards:
                    other_player.cards.remove(discarded_card)
            
            self.lives -= 1
            
            # Format discarded cards message
            discarded_info = ", ".join([f"{name}: {card}" for name, card in discarded_cards])
            
            if self.lives <= 0:
                self.game_over = True
                return {
                    "success": True, 
                    "lost_life": True,
                    "message": f"{player_name} played {card} - Wrong order! Discarded: {discarded_info}. Game Over!",
                    "game_over": True,
                    "discarded_cards": discarded_cards
                }
            
            # Check if level is complete after discarding
            total_cards_in_hands = sum(len(p.cards) for p in self.players.values())
            if total_cards_in_hands == 0:
                if self.level >= self.max_level:
                    self.game_over = True
                    self.victory = True
                    return {
                        "success": True,
                        "lost_life": True,
                        "message": f"{player_name} played {card} - Wrong order but level complete! Discarded: {discarded_info}. Victory!",
                        "level_complete": True,
                        "victory": True,
                        "discarded_cards": discarded_cards
                    }
                else:
                    return {
                        "success": True,
                        "lost_life": True,
                        "message": f"{player_name} played {card} - Wrong order but level complete! Discarded: {discarded_info}",
                        "level_complete": True,
                        "discarded_cards": discarded_cards
                    }
            
            return {
                "success": True,
                "lost_life": True,
                "message": f"{player_name} played {card} - Wrong order! Lost 1 life. Discarded: {discarded_info}",
                "discarded_cards": discarded_cards
            }
        
        # Check if level is complete
        total_cards_in_hands = sum(len(p.cards) for p in self.players.values())
        if total_cards_in_hands == 0:
            # Level complete!
            if self.level >= self.max_level:
                # Victory!
                self.game_over = True
                self.victory = True
                return {
                    "success": True,
                    "message": f"{player_name} played {card} - Victory! All {self.max_level} levels completed!",
                    "level_complete": True,
                    "victory": True
                }
            else:
                # Next level
                return {
                    "success": True,
                    "message": f"{player_name} played {card} - Level {self.level} complete!",
                    "level_complete": True
                }
        
        return {
            "success": True,
            "message": f"{player_name} played {card}"
        }
    
    def vote_shuriken(self, player_name: str, vote: bool):
        """Record a player's vote for using a shuriken"""
        self.shuriken_votes[player_name] = vote
    
    def check_shuriken_consensus(self) -> bool:
        """Check if all players voted to use shuriken"""
        if len(self.shuriken_votes) != len(self.players):
            return False
        return all(self.shuriken_votes.values())
    
    def vote_restart(self, player_name: str, vote: bool):
        """Record a player's vote for restarting the game"""
        player = self.players.get(player_name)
        if player:
            player.shuriken_vote = vote  # Reuse this flag for restart voting display
        self.restart_votes[player_name] = vote
    
    def check_restart_consensus(self) -> bool:
        """Check if all players voted to restart"""
        if len(self.restart_votes) != len(self.players):
            return False
        return all(self.restart_votes.values())
    
    def use_shuriken(self) -> dict:
        """Use a shuriken - all players discard lowest card"""
        if self.shurikens <= 0:
            return {"success": False, "message": "No shurikens available"}
        
        self.shurikens -= 1
        discarded = []
        
        for player in self.players.values():
            if player.cards:
                lowest = min(player.cards)
                player.cards.remove(lowest)
                discarded.append(f"{player.name}: {lowest}")
        
        self.shuriken_votes = {}
        
        return {
            "success": True,
            "message": f"Shuriken used! Discarded: {', '.join(discarded)}"
        }
    
    def next_level(self):
        """Progress to the next level"""
        self.level += 1
        
        # Award shuriken every 3 levels
        if self.level % 3 == 0 and self.shurikens < self.max_shurikens:
            self.shurikens += 1
        
        self.deal_cards()
    
    def get_state_for_player(self, player_name: str) -> dict:
        """Get game state customized for a specific player"""
        player = self.players.get(player_name)
        if not player:
            return {}
        
        return {
            "player_name": player_name,
            "player_cards": player.cards,
            "level": self.level,
            "max_level": self.max_level,
            "lives": self.lives,
            "max_lives": self.max_lives,
            "shurikens": self.shurikens,
            "max_shurikens": self.max_shurikens,
            "played_cards": self.played_cards,
            "game_started": self.game_started,
            "game_over": self.game_over,
            "victory": self.victory,
            "players": [
                {
                    "name": p.name,
                    "card_count": len(p.cards),
                    "ready": p.ready,
                    "shuriken_vote": p.shuriken_vote
                }
                for p in self.players.values()
            ],
            "shuriken_voting": len(self.shuriken_votes) > 0,
            "shuriken_votes_count": sum(1 for v in self.shuriken_votes.values() if v),
            "restart_voting": len(self.restart_votes) > 0,
            "restart_votes_count": sum(1 for v in self.restart_votes.values() if v),
            "last_played_by": self.last_played_by
        }


# Global game state
game = GameState()


async def broadcast_state():
    """Send updated game state to all connected players"""
    for player_name, player in game.players.items():
        try:
            state = game.get_state_for_player(player_name)
            await player.websocket.send_json({
                "type": "game_state",
                "data": state
            })
        except Exception as e:
            print(f"Error broadcasting to {player_name}: {e}")


async def broadcast_message(message: str, msg_type: str = "info"):
    """Send a message to all players"""
    for player in game.players.values():
        try:
            await player.websocket.send_json({
                "type": "message",
                "data": {
                    "message": message,
                    "msg_type": msg_type,
                    "timestamp": datetime.now().isoformat()
                }
            })
        except Exception as e:
            print(f"Error sending message: {e}")


@app.get("/")
async def root():
    return {
        "message": "The Mind Game Server",
        "players": len(game.players),
        "game_started": game.game_started
    }


@app.get("/status")
async def status():
    """Get server status"""
    return {
        "players": [p.name for p in game.players.values()],
        "player_count": len(game.players),
        "game_started": game.game_started,
        "level": game.level if game.game_started else 0
    }


@app.websocket("/ws/{player_name}")
async def websocket_endpoint(websocket: WebSocket, player_name: str):
    await websocket.accept()
    
    # Check if game is full
    if len(game.players) >= 4 and player_name not in game.players:
        await websocket.send_json({
            "type": "error",
            "data": {"message": "Game is full (max 4 players)"}
        })
        await websocket.close()
        return
    
    # Check if name is taken
    if player_name in game.players:
        await websocket.send_json({
            "type": "error",
            "data": {"message": "Name already taken"}
        })
        await websocket.close()
        return
    
    # Add player
    player = Player(player_name, websocket)
    game.players[player_name] = player
    
    print(f"Player {player_name} connected. Total players: {len(game.players)}")
    
    await broadcast_message(f"{player_name} joined the game!", "success")
    await broadcast_state()
    
    try:
        while True:
            data = await websocket.receive_json()
            action = data.get("action")
            
            if action == "ready":
                player.ready = True
                await broadcast_message(f"{player_name} is ready!")
                await broadcast_state()
                
                # Start game if all players are ready and we have at least 2
                if len(game.players) >= 2 and all(p.ready for p in game.players.values()):
                    game.start_game()
                    await broadcast_message("Game starting!", "success")
                    await broadcast_state()
            
            elif action == "play_card":
                card = data.get("card")
                if card and game.game_started and not game.game_over:
                    result = game.play_card(player_name, card)
                    
                    await broadcast_message(result["message"], 
                                          "error" if result.get("lost_life") else "info")
                    await broadcast_state()
                    
                    # Handle level progression
                    if result.get("level_complete") and not result.get("victory"):
                        await asyncio.sleep(2)
                        game.next_level()
                        await broadcast_message(f"Starting Level {game.level}!", "success")
                        await broadcast_state()
            
            elif action == "vote_shuriken":
                vote = data.get("vote", False)
                if game.shurikens > 0:
                    player.shuriken_vote = vote
                    game.vote_shuriken(player_name, vote)
                    
                    await broadcast_message(
                        f"{player_name} {'wants' if vote else 'declined'} to use a shuriken"
                    )
                    await broadcast_state()
                    
                    # Check for consensus
                    if game.check_shuriken_consensus():
                        result = game.use_shuriken()
                        await broadcast_message(result["message"], "success")
                        await broadcast_state()
            
            elif action == "vote_restart":
                vote = data.get("vote", False)
                if game.game_started:
                    game.vote_restart(player_name, vote)
                    
                    await broadcast_message(
                        f"{player_name} {'wants' if vote else 'declined'} to restart the game"
                    )
                    await broadcast_state()
                    
                    # Check for consensus
                    if game.check_restart_consensus():
                        game.reset()
                        await broadcast_message("All players agreed! Restarting game from Level 1.", "success")
                        await broadcast_state()
            
            elif action == "leave":
                # Player wants to leave
                await websocket.send_json({
                    "type": "message",
                    "data": {
                        "message": "You left the game.",
                        "msg_type": "info"
                    }
                })
                await websocket.close()
                # The disconnect handling will be done in the except block
                return
            
            elif action == "new_game":
                game.reset()
                await broadcast_message("Game reset! Get ready for a new game.", "info")
                await broadcast_state()
                
    except WebSocketDisconnect:
        # Remove player
        del game.players[player_name]
        print(f"Player {player_name} disconnected. Remaining: {len(game.players)}")
        
        await broadcast_message(f"{player_name} left the game.", "warning")
        
        # Reset game if a player leaves during active game
        if game.game_started and not game.game_over:
            game.reset()
            await broadcast_message("Game reset due to player disconnect.", "warning")
        
        await broadcast_state()


if __name__ == "__main__":
    print("""
    ╔════════════════════════════════════════╗
    ║       The Mind - Game Server          ║
    ╚════════════════════════════════════════╝
    
    Server starting on http://localhost:8000
    WebSocket endpoint: ws://localhost:8000/ws/{player_name}
    
    Waiting for players to connect...
    """)
    
    uvicorn.run(app, host="0.0.0.0", port=8000)

