package com.dogpound.craftsman;

import net.minecraft.block.BlockPane;
import net.minecraft.block.SoundType;
import net.minecraft.block.material.Material;
import net.minecraft.util.BlockRenderLayer;
import net.minecraftforge.fml.relauncher.Side;
import net.minecraftforge.fml.relauncher.SideOnly;

/** Mosaic / one-way glass panes: vanilla pane behaviour, our textures. */
public class CCPane extends BlockPane {
    public CCPane() {
        super(Material.GLASS, false);
        setHardness(0.3f);
        setSoundType(SoundType.GLASS);
    }

    @SideOnly(Side.CLIENT)
    @Override
    public BlockRenderLayer getBlockLayer() { return BlockRenderLayer.TRANSLUCENT; }
}
