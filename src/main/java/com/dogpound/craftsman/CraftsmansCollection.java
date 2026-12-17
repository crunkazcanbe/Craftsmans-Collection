package com.dogpound.craftsman;

import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import net.minecraft.block.Block;
import net.minecraft.creativetab.CreativeTabs;
import net.minecraft.item.Item;
import net.minecraft.item.ItemBlock;
import net.minecraft.item.ItemStack;
import net.minecraft.util.ResourceLocation;
import net.minecraftforge.event.RegistryEvent;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.common.event.FMLPreInitializationEvent;
import net.minecraftforge.fml.common.eventhandler.SubscribeEvent;
import net.minecraftforge.fml.common.registry.EntityRegistry;
import net.minecraftforge.fml.common.registry.GameRegistry;

import java.io.InputStreamReader;
import java.io.Reader;
import java.nio.charset.StandardCharsets;
import java.util.*;

@Mod(modid = CraftsmansCollection.MODID, name = "Craftsman's Collection", version = "0.1.0", acceptedMinecraftVersions = "[1.12.2]")
@Mod.EventBusSubscriber
public class CraftsmansCollection {
    public static final String MODID = "craftsman";
    public static final List<Block> BLOCKS = new ArrayList<>();
    public static final List<Item> ITEMS = new ArrayList<>();
    public static final Map<String, CreativeTabs> TABS = new LinkedHashMap<>();
    public static Item PAINTING;
    private static JsonObject data;

    static JsonObject data() {
        if (data == null) {
            try (Reader r = new InputStreamReader(CraftsmansCollection.class.getResourceAsStream("/assets/craftsman/cc_blocks.json"), StandardCharsets.UTF_8)) {
                data = new JsonParser().parse(r).getAsJsonObject();
            } catch (Exception e) { throw new RuntimeException("craftsman: cc_blocks.json missing", e); }
        }
        return data;
    }

    private static CreativeTabs tab(String name, String icon) {
        return TABS.computeIfAbsent(name, n -> new CreativeTabs("craftsman." + n) {
            @Override public ItemStack getTabIconItem() {
                Item i = Item.getByNameOrId(MODID + ":" + icon);
                return new ItemStack(i == null ? net.minecraft.init.Items.PAINTING : i);
            }
        });
    }

    @Mod.EventHandler
    public void preInit(FMLPreInitializationEvent e) {
        GameRegistry.registerTileEntity(TileStore.class, new ResourceLocation(MODID, "store"));
        EntityRegistry.registerModEntity(new ResourceLocation(MODID, "seat"), EntitySeat.class, "craftsman.seat", 0, this, 80, 20, false);
        EntityRegistry.registerModEntity(new ResourceLocation(MODID, "painting"), EntityCCPainting.class, "craftsman.painting", 1, this, 160, Integer.MAX_VALUE, false);
        for (JsonElement a : data().getAsJsonArray("paintings")) {
            com.google.gson.JsonArray x = a.getAsJsonArray();
            EntityCCPainting.ARTS.add(new String[]{x.get(0).getAsString(), x.get(1).getAsString(), x.get(2).getAsString()});
        }
    }

    @SubscribeEvent
    public static void blocks(RegistryEvent.Register<Block> ev) {
        JsonObject icons = data().getAsJsonObject("tabs");
        for (Map.Entry<String, JsonElement> t : icons.entrySet()) tab(t.getKey(), t.getValue().getAsString());
        for (JsonElement el : data().getAsJsonArray("blocks")) {
            PBDef d = PBDef.parse(el.getAsJsonObject());
            Block b = "pane".equals(d.kind) ? new CCPane() : CCBlock.make(d);
            b.setRegistryName(MODID, d.id).setUnlocalizedName(MODID + "." + d.id).setCreativeTab(TABS.get(d.tab));
            ev.getRegistry().register(b);
            BLOCKS.add(b);
        }
    }

    @SubscribeEvent
    public static void items(RegistryEvent.Register<Item> ev) {
        for (Block b : BLOCKS) {
            Item i = new ItemBlock(b).setRegistryName(b.getRegistryName());
            ev.getRegistry().register(i);
            ITEMS.add(i);
        }
        PAINTING = new ItemCCPainting().setRegistryName(MODID, "painting").setUnlocalizedName(MODID + ".painting").setCreativeTab(TABS.get("paintings"));
        ev.getRegistry().register(PAINTING);
        ITEMS.add(PAINTING);
    }
}
