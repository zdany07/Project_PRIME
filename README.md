# Project P.R.I.M.E.

PRIME is a small, open-source reasoning engine for biology. You describe how things affect each other in a plant, from light and receptors to genes and growth, and PRIME follows that chain to estimate what a change at the start does to the result.

My goal is a simple, open tool that helps researchers and growers test ideas about plant processes before running costly experiments.

It's an early prototype, and I'm building it in the open.

## How it works

The knowledge lives in `data/knowledge_graph.json`. Each node is a biological concept: an environmental input, a receptor protein, a physiological response, a gene or an outcome. Each link says how strongly one thing affects the next, as a weight between 0 and 1.

The POICA engine in `src/reasoning_engine.py` finds the path from an input to an outcome and multiplies the weights along the way. It also keeps a trace, so you can see every step of the reasoning and not just the final number.

Simple biological rules can then adjust the result. The first one is photo-inhibition: too much light stresses the plant.

## First experiment: blue light and radish

`simulation.py` asks one question. What blue light intensity gives radish (*Raphanus sativus*) the best carbon fixation?

PRIME follows this pathway:

Blue light → Phototropin → Stomata opening → CO2 intake → Carbon fixation

It tests light from 0% to 100% in steps of 10 and halves the outcome above 80% to account for stress. With the current weights, the answer is 80%.

## Try it

You need Python 3.10 or newer.

```bash
git clone https://github.com/zdany07/Project_PRIME.git
cd Project_PRIME
pip install -r requirements.txt
python simulation.py
```

You'll see the best intensity and the reasoning behind it:

```
📊 Optimization Complete.
Optimal Blue Light Intensity: 80%
Predicted Growth Factor: 40.32

🧠 Reasoning path at the optimal intensity:
   Input: Blue_Light (80)
   -> affects Phototropin (factor: 0.9) -> Level: 72.00
   -> affects Stomata_Opening (factor: 0.8) -> Level: 57.60
   -> affects CO2_Intake (factor: 1.0) -> Level: 57.60
   -> affects Carbon_Fixation (factor: 0.7) -> Level: 40.32
```

## Add your own pathway

1. Add your concepts to `nodes` in `data/knowledge_graph.json`, each with an `id` and a `type`.
2. Connect them in `edges` with a `source`, a `target` and a `weight` between 0 and 1.
3. Run it from your own script, the same way `simulation.py` does:

```python
from src.reasoning_engine import POICA_Engine

engine = POICA_Engine("data/knowledge_graph.json")
outcome, trace = engine.simulate_pathway("Blue_Light", "Carbon_Fixation", 50)
print(outcome)
print("\n".join(trace))
```

If there's no path between the two concepts, you get 0 and a note saying so.

## Project layout

```
data/knowledge_graph.json   the biological knowledge graph
src/reasoning_engine.py     the POICA reasoning engine
src/gene_model.py           a starting point for modelling genes and other entities
simulation.py               the blue light experiment
```

## What's next

- More pathways, starting with gene expression links like rbcL
- Weights based on published research instead of set by hand
- Tests and documentation
- A simple way for others to add and share their own experiments

Ideas, questions and contributions are very welcome. Open an issue and tell me what you'd like to model.

## License

MIT. Use it freely, just keep the credit.
