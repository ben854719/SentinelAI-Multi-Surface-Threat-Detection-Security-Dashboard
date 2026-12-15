import plotly.graph_objects as go
import numpy as np


def create_threat_sphere():

    fig = go.Figure()

    # =====================================================
    # CYBER SPHERE
    # =====================================================

    phi = np.linspace(0, np.pi, 60)
    theta = np.linspace(0, 2 * np.pi, 120)

    x = np.outer(np.sin(phi), np.cos(theta))
    y = np.outer(np.sin(phi), np.sin(theta))
    z = np.outer(np.cos(phi), np.ones_like(theta))

    fig.add_trace(
        go.Surface(
            x=x,
            y=y,
            z=z,
            colorscale="Blues",
            opacity=0.25,
            showscale=False,
            hoverinfo="skip",
            name="Threat Sphere"
        )
    )

    # =====================================================
    # EMAIL PHISHING THREATS
    # =====================================================

    fig.add_trace(
        go.Scatter3d(
            x=[0.7, -0.5, 0.3],
            y=[0.2, 0.6, -0.7],
            z=[0.6, -0.4, 0.5],
            mode="markers+text",
            text=["Email-1", "Email-2", "Email-3"],
            marker=dict(
                size=10,
                color="red"
            ),
            name="Phishing Attacks"
        )
    )

    # =====================================================
    # BANKING FRAUD EVENTS
    # =====================================================

    fig.add_trace(
        go.Scatter3d(
            x=[-0.8, 0.6],
            y=[0.1, -0.3],
            z=[0.4, 0.8],
            mode="markers+text",
            text=["Fraud-1", "Fraud-2"],
            marker=dict(
                size=14,
                color="orange"
            ),
            name="Fraud Detection"
        )
    )

    # =====================================================
    # DEVICE THREATS
    # =====================================================

    fig.add_trace(
        go.Scatter3d(
            x=[0.2, -0.4],
            y=[-0.9, 0.5],
            z=[0.3, -0.7],
            mode="markers",
            marker=dict(
                size=12,
                color="cyan"
            ),
            name="Device Threats"
        )
    )

    # =====================================================
    # WEBSITE RISKS
    # =====================================================

    fig.add_trace(
        go.Scatter3d(
            x=[0.5, -0.2],
            y=[0.8, -0.6],
            z=[-0.5, -0.2],
            mode="markers",
            marker=dict(
                size=12,
                color="magenta"
            ),
            name="Website Risks"
        )
    )

    # =====================================================
    # AI CORRELATIONS
    # =====================================================

    fig.add_trace(
        go.Scatter3d(
            x=[0.7, -0.8, None, -0.8, 0.5],
            y=[0.2, 0.1, None, 0.1, 0.8],
            z=[0.6, 0.4, None, 0.4, -0.5],
            mode="lines",
            line=dict(
                color="lime",
                width=8
            ),
            name="AI Correlations"
        )
    )

    # =====================================================
    # ANIMATION FRAMES
    # =====================================================

    frames = []

    for angle in range(0, 360, 3):
        frames.append(
            go.Frame(
                layout=dict(
                    scene_camera=dict(
                        eye=dict(
                            x=2.5 * np.cos(np.radians(angle)),
                            y=2.5 * np.sin(np.radians(angle)),
                            z=1.2
                        )
                    )
                )
            )
        )

    fig.frames = frames

    # =====================================================
    # LAYOUT
    # =====================================================

    fig.update_layout(
        title="SentinelAI 24/7 Threat Intelligence Sphere",
        template="plotly_dark",
        height=900,
        margin=dict(t=100),

        scene=dict(
            xaxis_visible=False,
            yaxis_visible=False,
            zaxis_visible=False,
            aspectmode="cube",
            camera=dict(
                eye=dict(
                    x=2.5,
                    y=2.5,
                    z=1.2
                )
            )
        ),

        updatemenus=[
            dict(
                type="buttons",
                showactive=False,
                x=0.5,
                y=1.12,
                xanchor="center",
                yanchor="top",

                buttons=[

                    dict(
                        label="Start Monitoring",
                        method="animate",
                        args=[
                            None,
                            dict(
                                frame=dict(duration=75),
                                fromcurrent=True,
                                mode="immediate"
                            )
                        ]
                    ),

                    dict(
                        label="Stop Monitoring",
                        method="animate",
                        args=[
                            [None],
                            dict(
                                frame=dict(duration=0),
                                mode="immediate"
                            )
                        ]
                    )
                ]
            )
        ]
    )

    return fig
