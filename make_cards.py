# Generates cards.json. Edit the wording below (or edit cards.json directly) to make the meanings your own.
import json

major = [
 ("The Fool","A fresh start, curiosity, a leap of faith","Recklessness, hesitation, ignoring the risks"),
 ("The Magician","Skill, focus, turning ideas into action","Scattered effort, manipulation, untapped potential"),
 ("The High Priestess","Intuition, mystery, listening inward","Secrets, ignoring your gut, surface-level thinking"),
 ("The Empress","Nurture, abundance, creativity, comfort","Smothering, creative block, neglecting yourself"),
 ("The Emperor","Structure, authority, stability, discipline","Rigidity, control issues, lack of boundaries"),
 ("The Hierophant","Tradition, shared values, learning from a mentor","Rebellion, dogma, breaking from convention"),
 ("The Lovers","Connection, alignment, an important choice","Misalignment, indecision, imbalance in a bond"),
 ("The Chariot","Determination, momentum, willpower","Lack of direction, aggression, losing control"),
 ("Strength","Courage, patience, quiet confidence","Self-doubt, raw impulse, depleted energy"),
 ("The Hermit","Solitude, reflection, seeking your own answers","Isolation, withdrawal, avoiding insight"),
 ("Wheel of Fortune","Cycles, change, luck turning","Resisting change, setbacks, bad timing"),
 ("Justice","Fairness, truth, accountability","Unfairness, dishonesty, avoiding consequences"),
 ("The Hanged Man","Pause, surrender, a new perspective","Stalling, pointless sacrifice, resistance"),
 ("Death","Endings, transformation, clearing the way","Clinging to the past, fear of change, stagnation"),
 ("Temperance","Balance, moderation, patience, blending","Excess, imbalance, impatience"),
 ("The Devil","Attachment, temptation, feeling stuck","Release, reclaiming power, breaking free"),
 ("The Tower","Sudden upheaval, revelation, false structures falling","Averting disaster, fear of change, slow collapse"),
 ("The Star","Hope, healing, renewed faith","Discouragement, disconnection, lost inspiration"),
 ("The Moon","Illusion, dreams, uncertainty, the subconscious","Clarity returning, confusion lifting, repressed fears"),
 ("The Sun","Joy, vitality, success, clarity","Temporary gloom, dimmed optimism, overexposure"),
 ("Judgement","Reckoning, awakening, answering a calling","Self-doubt, avoiding the call, harsh self-judgment"),
 ("The World","Completion, wholeness, achievement","Loose ends, delay, a goal not yet closed"),
]
suits = {
 "Wands":"energy, ambition and creative drive",
 "Cups":"emotions, relationships and intuition",
 "Swords":"thoughts, conflict and communication",
 "Pentacles":"work, money and the material world",
}
ranks = [
 ("Ace","A new beginning","A missed or blocked start"),
 ("Two","Balance, choices, partnership","Imbalance, indecision"),
 ("Three","Growth, collaboration, early results","Friction, delays, working alone"),
 ("Four","Stability, rest, consolidation","Stagnation, restlessness"),
 ("Five","Conflict, loss, challenge","Recovery, easing tension"),
 ("Six","Harmony, progress, giving and receiving","Unfinished business, lopsided exchange"),
 ("Seven","Reflection, assessment, perseverance","Doubt, scattered effort"),
 ("Eight","Movement, mastery, change of course","Stalling, burnout"),
 ("Nine","Near completion, resilience, solitude","Anxiety, exhaustion, fear of the end"),
 ("Ten","Culmination, fulfillment, a cycle closing","Overload, an ending resisted"),
 ("Page","Curiosity, a message, a beginner's mind","Immaturity, hesitation to learn"),
 ("Knight","Pursuit, action, a single-minded quest","Haste, restlessness, going nowhere"),
 ("Queen","Mastery felt inwardly, care, intuition","Insecurity, withdrawing, imbalance"),
 ("King","Mastery shown outwardly, leadership, control","Misuse of power, rigidity, detachment"),
]

cards = []
for i,(n,u,r) in enumerate(major):
    cards.append({"id":f"major-{i:02d}","name":n,"arcana":"major","number":i,"upright":u,"reversed":r,"image":None})
for s,theme in suits.items():
    for i,(rk,u,r) in enumerate(ranks, start=1):
        cards.append({"id":f"{s.lower()}-{i:02d}","name":f"{rk} of {s}","arcana":"minor","suit":s,"number":i,
            "upright":f"{u}, in the realm of {theme}","reversed":f"{r}, in the realm of {theme}","image":None})
json.dump(cards, open("cards.json","w"), indent=2, ensure_ascii=False)
print(len(cards),"cards")
