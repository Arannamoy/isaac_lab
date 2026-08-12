from isaaclab.app import AppLauncher

app_launcher = AppLauncher({"headless": False})
simulation_app = app_launcher.app


import isaaclab.sim as sim
from isaaclab.sim import SimulationContext



sim_cfg = sim.SimulationCfg(
    dt=0.01
)

sim_context = SimulationContext(sim_cfg)



cfg = sim.GroundPlaneCfg()
cfg.func("/World/Ground", cfg)



cube_cfg = sim.CuboidCfg(
    size=(1.0, 1.0, 1.0),
    visual_material=sim.PreviewSurfaceCfg(
        diffuse_color=(0.0, 0.5, 1.0)
    ),
)

cube_cfg.func(
    "/World/Cube",
    cube_cfg,
    translation=(0, 0, 0.5)
)


sim_context.reset()

print("Cube simulation running")


while simulation_app.is_running():
    sim_context.step()


simulation_app.close()