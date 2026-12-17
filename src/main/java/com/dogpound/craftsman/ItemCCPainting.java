package com.dogpound.craftsman;

import net.minecraft.entity.player.EntityPlayer;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.util.EnumActionResult;
import net.minecraft.util.EnumFacing;
import net.minecraft.util.EnumHand;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.World;

public class ItemCCPainting extends Item {
    @Override
    public EnumActionResult onItemUse(EntityPlayer p, World w, BlockPos pos, EnumHand hand, EnumFacing side, float hx, float hy, float hz) {
        ItemStack st = p.getHeldItem(hand);
        BlockPos at = pos.offset(side);
        if (!side.getAxis().isHorizontal() || !p.canPlayerEdit(at, side, st)) return EnumActionResult.FAIL;
        EntityCCPainting e = new EntityCCPainting(w, at, side);
        if (!e.onValidSurface()) return EnumActionResult.FAIL;
        if (!w.isRemote) { e.playPlaceSound(); w.spawnEntity(e); }
        if (!p.capabilities.isCreativeMode) st.shrink(1);
        return EnumActionResult.SUCCESS;
    }
}
