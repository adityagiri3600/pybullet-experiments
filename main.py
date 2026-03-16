import pybullet as p
import time
import pybullet_data
# for i in p.__dir__():
#     if not i.isupper():
#         print(i)
# for i in p.__dir__():
#     if 'CONTROL' in i:
#         print(i)
print(p.JOINT_REVOLUTE)
physicsClient = p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0,0,-10)
planeId = p.loadURDF("plane.urdf")
startPos = [0,0,1]
startOrientation = p.getQuaternionFromEuler([0,0,0])
boxId = p.loadURDF("kuka_iiwa/model.urdf",startPos, startOrientation)
p.loadURDF("./model.urdf",startPos, startOrientation)
njoints = p.getNumJoints(boxId)
for i in range(njoints):
    print(p.getJointInfo(boxId, i))
# print(p.VELOCITY_CONTROL)
p.setJointMotorControl2(boxId, 6, p.VELOCITY_CONTROL, targetVelocity=1000)

half = 0.03
gap = 0.002
col = p.createCollisionShape(p.GEOM_BOX, halfExtents=[half, half, half])
vis = p.createVisualShape(p.GEOM_BOX, halfExtents=[half, half, half])
cubies = []
for i in range(3):
    for j in range(3):
        for k in range(3):
            x = (i - 1) * (2 * half + gap)
            y = (j - 1) * (2 * half + gap)
            z = 0.5 + (k - 1) * (2 * half + gap)
            body = p.createMultiBody(baseMass=1,baseCollisionShapeIndex=col,baseVisualShapeIndex=vis,basePosition=[x, y, z]
            )
            cubies.append(body)
for i in range (10000):
    p.stepSimulation()
    time.sleep(1./240.)
    

cubePos, cubeOrn = p.getBasePositionAndOrientation(boxId)
print(cubePos,cubeOrn)
p.disconnect()
