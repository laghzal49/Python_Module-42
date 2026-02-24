# ex3/AggressiveStrategy.py
from __future__ import annotations

from typing import Any, Dict, List


class AggressiveStrategy:
    """
    Aggressive idea (kept simple):
    - Play lowest-cost cards first until mana runs out
    - Prefer playing creatures for board presence
    - Then cast damage spells
    - Attack the highest-priority target(s)
    """

    def __init__(self, starting_mana: int = 6) -> None:
        self.starting_mana = starting_mana

    def get_strategy_name(self) -> str:
        return "AggressiveStrategy"

    def prioritize_targets(self, available_targets: List[Any]) -> List[Any]:
        if not available_targets:
            return []
        strings = [t for t in available_targets if isinstance(t, str)]
        others = [t for t in available_targets if not isinstance(t, str)]
        strings.sort(
            key=lambda s: 0 if s.lower() in ("enemy player", "player") else 1)
        return strings + others

    def execute_turn(
            self, hand: List[Any], battlefield: List[Any]) -> Dict[str, Any]:
        available_mana = self.starting_mana

        def _cost(card: Any) -> int:
            info = getattr(card, "get_card_info", lambda: {})()
            c = info.get("cost", 999999)
            return int(c) if isinstance(c, int) else 999999

        def _type(card: Any) -> str:
            info = getattr(card, "get_card_info", lambda: {})()
            t = info.get("type", "")
            return str(t)

        type_rank = {"Creature": 0, "Spell": 1, "Artifact": 2}
        hand_sorted = sorted(
            hand, key=lambda c: (type_rank.get(_type(c), 99), _cost(c)))

        cards_played: List[str] = []
        mana_used = 0
        damage_dealt = 0

        # very simple "enemy targets"
        targets = self.prioritize_targets(["Enemy Player"])

        # play cards while possible
        remaining_hand: List[Any] = []
        for card in hand_sorted:
            if not hasattr(card, "is_playable") or not hasattr(card, "play"):
                remaining_hand.append(card)
                continue

            if card.is_playable(available_mana):
                result = card.play({"available_mana": available_mana})
                cards_played.append(result.get("card_played", str(card)))
                used = int(result.get("mana_used", 0))
                mana_used += used
                available_mana -= used

                # if it's a creature, add to battlefield
                if _type(card) == "Creature":
                    battlefield.append(card)

                # if it's a damage spell, count some damage in report
                effect = str(result.get("effect", ""))
                # keep it simple: parse a number if present
                for tok in effect.replace(",", " ").split():
                    if tok.isdigit():
                        damage_dealt += int(tok)
                        break
            else:
                remaining_hand.append(card)

        targets_attacked: List[str] = []
        if targets:
            target = targets[0]
            target_name = target if isinstance(target, str) else str(target)

            for creature in battlefield:
                if hasattr(creature, "attack_target"):
                    res = creature.attack_target(target_name)
                    targets_attacked.append(target_name)
                    dmg = res.get("damage_dealt")
                    if isinstance(dmg, int):
                        damage_dealt += dmg
                elif hasattr(creature, "attack"):
                    res = creature.attack(target_name)
                    targets_attacked.append(target_name)
                    dmg = res.get("damage")
                    if isinstance(dmg, int):
                        damage_dealt += dmg

        return {
            "strategy": self.get_strategy_name(),
            "hand_size_start": len(hand),
            "battlefield_size_start": len(battlefield),
            "actions": {
                "cards_played": cards_played,
                "mana_used": mana_used,
                "targets_attacked": targets_attacked,
                "damage_dealt": damage_dealt,
            },
            "hand_size_end": len(remaining_hand),
            "battlefield_size_end": len(battlefield),
        }
