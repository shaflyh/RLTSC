import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt

def parse_and_plot_tls_states(xml_file, output_name, num, agent):
    # Parse the XML file
    tree = ET.parse(xml_file)
    root = tree.getroot()
    
    # Initialize a dictionary to hold the state durations
    state_durations = {}
    
    # Process each tlsState in the XML
    last_time = None
    last_state = None
    first_time = None  # Variable to store the first time stamp
    
    for tlsState in root.findall('tlsState'):
        time = float(tlsState.get('time'))
        state = tlsState.get('state')
        
        # Skip yellow states and store the first time
        if 'y' in state:
            last_state = None  # Reset last_state to handle state changes correctly
            continue
        
        if first_time is None:
            first_time = time  # Set the first time stamp
        
        if last_state is not None and state == last_state:
            # Continue the current state duration
            state_durations[state][-1][1] = time - first_time  # Adjust time by subtracting first_time
        else:
            # New state or change in state
            if state not in state_durations:
                state_durations[state] = []
            state_durations[state].append([time - first_time, time - first_time])  # Adjust time by subtracting first_time
        
        last_state = state
        last_time = time
    
    # Calculating total time and percentages
    total_time = last_time - first_time
    print(f"Total time: {total_time} seconds")
    for state, ranges in state_durations.items():
        total_duration = sum(end - start for start, end in ranges)
        percentage = (total_duration / total_time) * 100
        print(f"State {state}: {total_duration} seconds, {percentage:.2f}%")
    
    # Plotting
    fig, ax = plt.subplots(figsize=(10, 3))  # Larger figure size for clarity
    unique_states = list(state_durations.keys())
    state_mapping = {state: f"Fase {i+1}" for i, state in enumerate(unique_states)}
    colors = plt.cm.get_cmap('tab10', len(unique_states))
    
    for i, (state, times) in enumerate(state_durations.items()):
        for start_end in times:
            ax.hlines(y=i, xmin=start_end[0], xmax=start_end[1], color=colors(i), linewidth=6, label=state_mapping[state] if start_end == times[0] else "")
    
    # Formatting the plot
    ax.set_yticks(range(len(unique_states)))
    ax.set_yticklabels([state_mapping[state] for state in unique_states])
    # ax.set_xlabel("Simulation Time (s)")
    # ax.set_ylabel("Traffic Light State")
    # ax.set_title("Traffic Light States Over Time")
    ax.set_xlabel("Waktu Simulasi (detik)")
    ax.set_ylabel(f"Fase Lalu Lintas")
    # ax.set_title(f"Fase Lalu Lintas Seiring Waktu oleh Agen {agent} dengan Serangan PGD")
    # ax.set_title(f"Fase Lalu Lintas Seiring Waktu oleh Agen {agent}")
    ax.set_title(f"Fase Lalu Lintas Persimpangan No.{num} Seiring Waktu dalam Serangan PGD oleh Agen {agent}")
    # ax.set_title(f"Fase Lalu Lintas Persimpangan No.{num} Seiring Waktu oleh Agen {agent}")
    # ax.legend(title="Fase", bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()

    plt.savefig(f'./tools/tls/{output_name}', dpi=300)
    # plt.savefig('./tools/r_tls_tp.png', dpi=300, transparent=True)
    # plt.show()
    plt.clf()


# Ingolstadt1
# parse_and_plot_tls_states(f'results/ingolstadt1/IDDQN2-queue-queue-Standard ε=0.05 PGD attack/tlsState/tl_1_100.xml',f'serangan/ingol1_standar.png',1,'Standar')
# parse_and_plot_tls_states('results/ingolstadt1/IDDQN2-queue-queue-Robust ε=0.05 PGD attack/tlsState/tl_1_100.xml','serangan/ingol1_robas.png',1,'Robas')
# parse_and_plot_tls_states(f'results/ingolstadt1/IDDQN2-queue-queue-Standar/tlsState/tl_1_1.xml',f'normal/ingol1_standar.png',1,'Standar')
# parse_and_plot_tls_states('results/ingolstadt1/IDDQN2-queue-queue-Robas/tlsState/tl_1_1.xml','normal/ingol1_robas.png',1,'Robas')

# Ingolstadt 7
# for num in range(1, 8):
#     parse_and_plot_tls_states(f'results/ingolstadt7/IDDQN3-all_norm-queue-Agen Standar PGD attack/tlsState/1_tl_{num}.xml',f'serangan/ingol7/standar/tls_{num}.png', num,'Standar')
#     parse_and_plot_tls_states(f'results/ingolstadt7/IDDQN3-all_norm-queue-Agen Robas PGD attack/tlsState/1_tl_{num}.xml',f'serangan/ingol7/robas/tls_{num}.png', num,'Robas')
for num in range(1, 8):
    parse_and_plot_tls_states(f'results/ingolstadt7/IDDQN3-all_norm-queue-Agen Standar/tlsState/1_tl_{num}.xml',f'normal/ingol7/standar/tls_{num}.png', num,'Standar')
    parse_and_plot_tls_states(f'results/ingolstadt7/IDDQN3-all_norm-queue-Agen Robas/tlsState/1_tl_{num}.xml',f'normal/ingol7/robas/tls_{num}.png', num,'Robas')


# Jakarta1
# for num in range(1, 32):
#     parse_and_plot_tls_states(f'results/jakarta1/IDDQN3-all_norm-queue-Agen Standar PGD attack/tlsState/1_tl_{num}.xml',f'serangan/jkt1/standar/tls_{num}.png', num,'Standar')
#     parse_and_plot_tls_states(f'results/jakarta1/IDDQN3-all_norm-queue-Agen Robas PGD attack/tlsState/1_tl_{num}.xml',f'serangan/jkt1/robas/tls_{num}.png', num,'Robas')
# for num in range(1, 32):
#     parse_and_plot_tls_states(f'results/jakarta1/IDDQN3-all_norm-queue-Agen Standar/tlsState/1_tl_{num}.xml',f'normal/jkt1/standar/tls_{num}.png', num,'Standar')
#     parse_and_plot_tls_states(f'results/jakarta1/IDDQN3-all_norm-queue-Agen Robas/tlsState/1_tl_{num}.xml',f'normal/jkt1/robas/tls_{num}.png', num,'Robas')



