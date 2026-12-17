package com.dogpound.craftsman;

import net.minecraft.entity.player.EntityPlayer;
import net.minecraft.inventory.IInventory;
import net.minecraft.inventory.ItemStackHelper;
import net.minecraft.item.ItemStack;
import net.minecraft.nbt.NBTTagCompound;
import net.minecraft.tileentity.TileEntity;
import net.minecraft.util.NonNullList;
import net.minecraft.util.text.ITextComponent;
import net.minecraft.util.text.TextComponentTranslation;

/** Drawer / cabinet / wardrobe / present storage, opened with the vanilla chest screen. */
public class TileStore extends TileEntity implements IInventory {
    private NonNullList<ItemStack> items;

    public TileStore() { this(27); }
    public TileStore(int size) { items = NonNullList.withSize(size, ItemStack.EMPTY); }

    @Override
    public void readFromNBT(NBTTagCompound n) {
        super.readFromNBT(n);
        items = NonNullList.withSize(Math.max(9, n.getInteger("Size")), ItemStack.EMPTY);
        ItemStackHelper.loadAllItems(n, items);
    }

    @Override
    public NBTTagCompound writeToNBT(NBTTagCompound n) {
        super.writeToNBT(n);
        n.setInteger("Size", items.size());
        ItemStackHelper.saveAllItems(n, items);
        return n;
    }

    @Override public int getSizeInventory() { return items.size(); }
    @Override public boolean isEmpty() { for (ItemStack s : items) if (!s.isEmpty()) return false; return true; }
    @Override public ItemStack getStackInSlot(int i) { return items.get(i); }
    @Override public ItemStack decrStackSize(int i, int c) { ItemStack s = ItemStackHelper.getAndSplit(items, i, c); if (!s.isEmpty()) markDirty(); return s; }
    @Override public ItemStack removeStackFromSlot(int i) { return ItemStackHelper.getAndRemove(items, i); }
    @Override public void setInventorySlotContents(int i, ItemStack s) { items.set(i, s); markDirty(); }
    @Override public int getInventoryStackLimit() { return 64; }
    @Override public boolean isUsableByPlayer(EntityPlayer p) { return world.getTileEntity(pos) == this && p.getDistanceSq(pos) <= 64; }
    @Override public void openInventory(EntityPlayer p) {
        world.playSound(null, pos, net.minecraft.init.SoundEvents.BLOCK_WOODEN_TRAPDOOR_OPEN, net.minecraft.util.SoundCategory.BLOCKS, 0.5f, 1.3f);
    }
    @Override public void closeInventory(EntityPlayer p) {
        world.playSound(null, pos, net.minecraft.init.SoundEvents.BLOCK_WOODEN_TRAPDOOR_CLOSE, net.minecraft.util.SoundCategory.BLOCKS, 0.5f, 1.3f);
    }
    @Override public boolean isItemValidForSlot(int i, ItemStack s) { return true; }
    @Override public int getField(int id) { return 0; }
    @Override public void setField(int id, int v) {}
    @Override public int getFieldCount() { return 0; }
    @Override public void clear() { items.clear(); }
    @Override public String getName() { return getBlockType().getUnlocalizedName() + ".name"; }
    @Override public boolean hasCustomName() { return false; }
    @Override public ITextComponent getDisplayName() { return new TextComponentTranslation(getName()); }
}
