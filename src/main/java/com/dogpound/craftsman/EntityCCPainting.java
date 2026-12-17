package com.dogpound.craftsman;

import io.netty.buffer.ByteBuf;
import net.minecraft.entity.Entity;
import net.minecraft.entity.EntityHanging;
import net.minecraft.entity.player.EntityPlayer;
import net.minecraft.init.SoundEvents;
import net.minecraft.item.ItemStack;
import net.minecraft.nbt.NBTTagCompound;
import net.minecraft.util.EnumFacing;
import net.minecraft.util.EnumHand;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.World;
import net.minecraftforge.fml.common.registry.IEntityAdditionalSpawnData;

import java.util.ArrayList;
import java.util.List;

/** Our own paintings (own art), each with its own texture. Sneak + empty hand cycles to the next one that fits. */
public class EntityCCPainting extends EntityHanging implements IEntityAdditionalSpawnData {
    public static final List<String[]> ARTS = new ArrayList<>(); // {name, wPx, hPx}
    public int art;

    public EntityCCPainting(World w) { super(w); }

    public EntityCCPainting(World w, BlockPos pos, EnumFacing f) {
        super(w, pos);
        List<Integer> fit = new ArrayList<>();
        for (int i = 0; i < ARTS.size(); i++) {
            art = i;
            updateFacingWithBoundingBox(f);
            if (onValidSurface()) fit.add(i);
        }
        if (!fit.isEmpty()) {
            int best = 0;
            for (int i : fit) best = Math.max(best, w(i) * h(i));
            List<Integer> big = new ArrayList<>();
            for (int i : fit) if (w(i) * h(i) == best || rand.nextInt(3) == 0) big.add(i);
            art = big.get(rand.nextInt(big.size()));
        }
        updateFacingWithBoundingBox(f);
    }

    static int w(int i) { return Integer.parseInt(ARTS.get(i)[1]); }
    static int h(int i) { return Integer.parseInt(ARTS.get(i)[2]); }

    @Override
    public boolean processInitialInteract(EntityPlayer p, EnumHand hand) {
        if (!p.isSneaking() || !p.getHeldItem(hand).isEmpty()) return false;
        if (world.isRemote) return true;
        int start = art;
        for (int k = 1; k <= ARTS.size(); k++) {
            art = (start + k) % ARTS.size();
            updateFacingWithBoundingBox(facingDirection);
            if (onValidSurface()) break;
        }
        // respawn so clients get the new art + box
        EntityCCPainting n = new EntityCCPainting(world);
        n.hangingPosition = hangingPosition;
        n.art = art;
        n.updateFacingWithBoundingBox(facingDirection);
        setDead();
        world.spawnEntity(n);
        return true;
    }

    @Override public int getWidthPixels() { return ARTS.isEmpty() ? 16 : w(art); }
    @Override public int getHeightPixels() { return ARTS.isEmpty() ? 16 : h(art); }

    @Override
    public void onBroken(Entity e) {
        if (!world.getGameRules().getBoolean("doEntityDrops")) return;
        playSound(SoundEvents.ENTITY_PAINTING_BREAK, 1f, 1f);
        if (e instanceof EntityPlayer && ((EntityPlayer) e).capabilities.isCreativeMode) return;
        entityDropItem(new ItemStack(CraftsmansCollection.PAINTING), 0f);
    }

    @Override public void playPlaceSound() { playSound(SoundEvents.ENTITY_PAINTING_PLACE, 1f, 1f); }

    @Override
    public void writeEntityToNBT(NBTTagCompound n) {
        n.setString("Art", ARTS.get(art)[0]);
        super.writeEntityToNBT(n);
    }

    @Override
    public void readEntityFromNBT(NBTTagCompound n) {
        String a = n.getString("Art");
        for (int i = 0; i < ARTS.size(); i++) if (ARTS.get(i)[0].equals(a)) art = i;
        super.readEntityFromNBT(n);
    }

    @Override
    public void setLocationAndAngles(double x, double y, double z, float yaw, float pitch) { setPosition(x, y, z); }

    @Override
    public void setPositionAndRotationDirect(double x, double y, double z, float yaw, float pitch, int inc, boolean tp) {
        setPosition(hangingPosition.getX() + 0.0, hangingPosition.getY() + 0.0, hangingPosition.getZ() + 0.0);
        updateFacingWithBoundingBox(facingDirection);
    }

    @Override
    public void writeSpawnData(ByteBuf b) {
        b.writeInt(art);
        b.writeLong(hangingPosition.toLong());
        b.writeByte(facingDirection.getHorizontalIndex());
    }

    @Override
    public void readSpawnData(ByteBuf b) {
        art = b.readInt();
        hangingPosition = BlockPos.fromLong(b.readLong());
        updateFacingWithBoundingBox(EnumFacing.getHorizontal(b.readByte()));
    }
}
