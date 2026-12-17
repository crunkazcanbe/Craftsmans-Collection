package com.dogpound.craftsman;

import net.minecraft.entity.Entity;
import net.minecraft.entity.player.EntityPlayer;
import net.minecraft.nbt.NBTTagCompound;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.World;

import java.util.List;

/** Invisible mount for chairs, stools, couches and benches. */
public class EntitySeat extends Entity {
    private BlockPos home;

    public EntitySeat(World w) { super(w); setSize(0.01f, 0.01f); noClip = true; }

    static void sit(World w, BlockPos pos, float y, EntityPlayer p) {
        List<EntitySeat> l = w.getEntitiesWithinAABB(EntitySeat.class, new net.minecraft.util.math.AxisAlignedBB(pos));
        if (!l.isEmpty()) { if (l.get(0).getPassengers().isEmpty()) p.startRiding(l.get(0)); return; }
        EntitySeat s = new EntitySeat(w);
        s.home = pos;
        s.setPosition(pos.getX() + 0.5, pos.getY() + y, pos.getZ() + 0.5);
        w.spawnEntity(s);
        p.startRiding(s);
    }

    @Override
    public void onUpdate() {
        super.onUpdate();
        if (world.isRemote) return;
        if (home == null) home = new BlockPos(this);
        if (getPassengers().isEmpty() || !(world.getBlockState(home).getBlock() instanceof CCBlock)) setDead();
    }

    @Override public double getMountedYOffset() { return 0; }
    @Override protected void entityInit() {}
    @Override protected void readEntityFromNBT(NBTTagCompound n) {}
    @Override protected void writeEntityToNBT(NBTTagCompound n) {}
    @Override public boolean shouldRiderSit() { return true; }
}
