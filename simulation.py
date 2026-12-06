import pandas as pd
import matplotlib.pyplot as plt
from src.reasoning_engine import POICA_Engine

def run_experiment():
    print("--- Starting Project P.R.I.M.E. Simulation ---")
    
    # 1. Initialize the Reasoning Engine
    engine = POICA_Engine('data/knowledge_graph.json')
    
    # 2. Define the Experiment: Optimizing Blue Light for Carbon Fixation
    print("\n🔬 Experiment: Optimizing Blue Light Intensity for Raphanus sativus")
    
    light_intensities = range(0, 110, 10) # 0% to 100% intensity
    results = []

    # 3. Run the POICA Algorithm
    for intensity in light_intensities:
        # Ask the engine to reason from Input -> Outcome
        outcome, trace = engine.simulate_pathway("Blue_Light", "Carbon_Fixation", intensity)
        
        # Add a biological constraint (Rule-based reasoning): 
        # If light is too high (>80), photo-inhibition damages the plant.
        if intensity > 80:
            outcome *= 0.5 # Penalty for stress
        
        results.append({"Light_Intensity": intensity, "Growth_Outcome": outcome, "Trace": trace})

    # 4. Analyze Results
    df = pd.DataFrame(results)
    best_condition = df.loc[df['Growth_Outcome'].idxmax()]
    
    print("\n📊 Optimization Complete.")
    print(f"Optimal Blue Light Intensity: {best_condition['Light_Intensity']}%")
    print(f"Predicted Growth Factor: {best_condition['Growth_Outcome']:.2f}")

    # Show how the engine reached that answer
    print("\n🧠 Reasoning path at the optimal intensity:")
    for step in best_condition['Trace']:
        print("   " + step.strip())

    # 5. Visualize (Optional - if you have matplotlib)
    # df.plot(x='Light_Intensity', y='Growth_Outcome', title='POICA Growth Optimization Curve')
    # plt.show()

if __name__ == "__main__":
    run_experiment()