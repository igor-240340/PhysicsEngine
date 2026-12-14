import pybullet as p
import time
import numpy as np

ppp = p.connect(p.GUI)
p.setAdditionalSearchPath("D:\\Temp\\pybullet\\RefCuboid")
p.setGravity(0,0,0)

plane_id = p.loadURDF("plane.urdf")

half_extents = [0.5, 0.3, 0.2]
mass = 2.0
col_id = p.createCollisionShape(p.GEOM_BOX, halfExtents=half_extents)
vis_id = p.createVisualShape(p.GEOM_BOX, halfExtents=half_extents, rgbaColor=[0.8,0.2,0.2,1])
cube_id = p.createMultiBody(baseMass=mass,
                            baseCollisionShapeIndex=col_id,
                            baseVisualShapeIndex=vis_id,
                            basePosition=[0,0,1],
                            baseOrientation=[0,0,0,1])
                            #baseOrientation=[0,0,0.0,1])

p.changeDynamics(cube_id, -1, linearDamping=0, angularDamping=0)

torque = [300, 0, 300]
p.applyExternalTorque(cube_id, -1, torque, p.WORLD_FRAME)

AXIS_LEN = 10
c = 0;
while p.isConnected():    
    p.stepSimulation()

    '''
    c+=1
    if c == 100:
        torque = [300, 0, 0]
        p.applyExternalTorque(cube_id, -1, torque, p.LINK_FRAME)

    if c == 200:
        torque = [0, 0, 300]
        p.applyExternalTorque(cube_id, -1, torque, p.LINK_FRAME)
    '''
    
    pos, orn = p.getBasePositionAndOrientation(cube_id)
    lin_vel, ang_vel = p.getBaseVelocity(cube_id)
    print(f"Orientation={orn}, Angular vel={ang_vel}")

    dyn = p.getDynamicsInfo(cube_id, -1)
    inertia_diag = dyn[2]

    R = np.array(p.getMatrixFromQuaternion(orn)).reshape(3,3)
    I_body = np.diag(inertia_diag)
    I_world = R.dot(I_body).dot(R.T)
    print(f"Inertia=\n{I_world}")

    # Clear old debug lines
    p.removeAllUserDebugItems()

    # Draw local frame axes
    x_axis = pos + AXIS_LEN * R[:,0]
    y_axis = pos + AXIS_LEN * R[:,1]
    z_axis = pos + AXIS_LEN * R[:,2]

    p.addUserDebugLine(pos, x_axis, [1, 0, 0], lineWidth=3)
    p.addUserDebugLine(pos, y_axis, [0, 1, 0], lineWidth=3)
    p.addUserDebugLine(pos, z_axis, [0, 0, 1], lineWidth=3)

    time.sleep(1.0/240.0)

p.disconnect()
