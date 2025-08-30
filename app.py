import gradio as gr
import numpy as np

def calculate_pump_power(Q, H, rho, g, eta):
    """
    Calculate the pump power required for a fluid system.
    
    Parameters:
    Q  : Flow rate (m³/s)
    H  : Head (m)
    rho: Density of the fluid (kg/m³)
    g  : Gravitational acceleration (m/s²)
    eta: Pump efficiency (dimensionless)
    
    Returns:
    P : Pump power (W)
    """
    P = (Q * H * rho * g) / eta
    return P

def pump_power_calculator(Q, H, rho, g, eta):
    """
    This function is designed for Gradio interface. It takes inputs and returns the pump power.
    """
    power = calculate_pump_power(Q, H, rho, g, eta)
    return f"The pump power required is: {power:.2f} Watts"

# Define the Gradio interface
iface = gr.Interface(
    fn=pump_power_calculator,
    inputs=[
        gr.Number(value=1.0, label="Flow Rate (Q) [m³/s]", precision=2),
        gr.Number(value=10.0, label="Head (H) [meters]", precision=2),
        gr.Number(value=1000.0, label="Density of Fluid (ρ) [kg/m³]", precision=2),
        gr.Number(value=9.81, label="Gravitational Acceleration (g) [m/s²]", precision=2),
        gr.Number(value=0.85, label="Pump Efficiency (η)", precision=2)
    ],
    outputs="text",
    title="Pump Power Calculator",
    description="This tool calculates the power required for a pump based on flow rate, head, fluid density, gravitational acceleration, and efficiency."
)

# Launch the Gradio app
iface.launch()
