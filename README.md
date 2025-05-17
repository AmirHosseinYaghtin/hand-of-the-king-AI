# 🏆 Game of Thrones: Hand of the King AI Agent  
*"When you play the game of thrones, you win or you die."*  

![image](https://github.com/user-attachments/assets/b08ecac6-25f7-4c81-821c-c2842ecf5f32)

## 📖 Overview  
An AI agent for the *Game of Thrones: Hand of the King* board game, leveraging heuristic algorithms (Minimax, Genetic Algorithms) to strategically control characters, territories, and companion cards. The agent competes to dominate Westeros by outmaneuvering opponents through tactical moves and companion card synergies.

## 🛠 Installation
### Prerequisites
- Python 3.8+
- Required libraries: `numpy`, `pygame`, `json`, `argparse`, `moviepy==1.0.3`
  
---

## 🎮 Game Rules  
### **Phase 1: Core Mechanics**  
- Move **Varys** to capture character cards and earn house banners.  
- **Winning**: Player with the most banners (ties broken by largest controlled house).  

### **Phase 2: Companion Cards**  
- **New Abilities**:  
  - **John Snow**: Counts as 2 cards for a chosen house.  
  - **Melisandre**: Grants an extra turn.  
  - **Ramsey Snow**: Swaps two characters’ positions.  

---

## 🤖 AI Implementation  
### **Phase 1: Minimax**  
- **Input**: Board state (`cards`), player/house stats.  
- **Output**: Integer (0–35) for Varys’ target card.  

### **Phase 2: Enhanced Strategy**  
- **Companion Handling**:  
  - Output varies by card (e.g., `[companion_name, target_card]`).  
  - Genetic Algorithms optimize heuristic weights.  

### Key Method  
Override `get_move()` in your agent to process game state and return actions.  

--- 
