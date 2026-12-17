package com.dogpound.craftsman.client;

import com.dogpound.craftsman.CraftsmansCollection;
import com.dogpound.craftsman.EntityCCPainting;
import com.dogpound.craftsman.EntitySeat;
import net.minecraft.client.renderer.block.model.ModelResourceLocation;
import net.minecraft.client.renderer.entity.Render;
import net.minecraft.item.Item;
import net.minecraftforge.client.event.ModelRegistryEvent;
import net.minecraftforge.client.model.ModelLoader;
import net.minecraftforge.fml.client.registry.RenderingRegistry;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.common.eventhandler.SubscribeEvent;
import net.minecraftforge.fml.relauncher.Side;

@Mod.EventBusSubscriber(value = Side.CLIENT, modid = CraftsmansCollection.MODID)
public class ClientEvents {
    @SubscribeEvent
    public static void models(ModelRegistryEvent e) {
        for (Item i : CraftsmansCollection.ITEMS)
            ModelLoader.setCustomModelResourceLocation(i, 0, new ModelResourceLocation(i.getRegistryName(), "inventory"));
        RenderingRegistry.registerEntityRenderingHandler(EntityCCPainting.class, RenderCCPainting::new);
        RenderingRegistry.registerEntityRenderingHandler(EntitySeat.class, m -> new Render<EntitySeat>(m) {
            @Override protected net.minecraft.util.ResourceLocation getEntityTexture(EntitySeat s) { return null; }
            @Override public void doRender(EntitySeat s, double x, double y, double z, float yaw, float pt) {}
        });
    }
}
