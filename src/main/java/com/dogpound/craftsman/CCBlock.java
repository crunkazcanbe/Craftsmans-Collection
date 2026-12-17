package com.dogpound.craftsman;

import net.minecraft.block.Block;
import net.minecraft.block.SoundType;
import net.minecraft.block.material.Material;
import net.minecraft.block.properties.IProperty;
import net.minecraft.block.properties.PropertyBool;
import net.minecraft.block.properties.PropertyDirection;
import net.minecraft.block.properties.PropertyEnum;
import net.minecraft.block.properties.PropertyInteger;
import net.minecraft.block.state.BlockFaceShape;
import net.minecraft.block.state.BlockStateContainer;
import net.minecraft.block.state.IBlockState;
import net.minecraft.entity.Entity;
import net.minecraft.entity.EntityLivingBase;
import net.minecraft.entity.player.EntityPlayer;
import net.minecraft.init.Items;
import net.minecraft.init.SoundEvents;
import net.minecraft.inventory.IInventory;
import net.minecraft.inventory.InventoryHelper;
import net.minecraft.item.ItemBlock;
import net.minecraft.item.ItemStack;
import net.minecraft.potion.PotionUtils;
import net.minecraft.init.PotionTypes;
import net.minecraft.tileentity.TileEntity;
import net.minecraft.util.BlockRenderLayer;
import net.minecraft.util.EnumFacing;
import net.minecraft.util.EnumHand;
import net.minecraft.util.EnumParticleTypes;
import net.minecraft.util.IStringSerializable;
import net.minecraft.util.SoundCategory;
import net.minecraft.util.SoundEvent;
import net.minecraft.util.math.AxisAlignedBB;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.IBlockAccess;
import net.minecraft.world.World;
import net.minecraftforge.fml.relauncher.Side;
import net.minecraftforge.fml.relauncher.SideOnly;

import java.util.*;

/** Generic data-driven block: facing + optional open/lit, stacking, side joins, roof corners, rails, gutters, seats, storage. */
public class CCBlock extends Block {
    public enum Conn implements IStringSerializable {
        SINGLE, BOTH, NEG, POS;
        public String getName() { return name().toLowerCase(Locale.ROOT); }
        static Conn of(boolean neg, boolean pos) { return neg ? (pos ? BOTH : NEG) : (pos ? POS : SINGLE); }
    }
    public enum Shape implements IStringSerializable {
        STRAIGHT, INNER_LEFT, INNER_RIGHT, OUTER_LEFT, OUTER_RIGHT;
        public String getName() { return name().toLowerCase(Locale.ROOT); }
    }

    public static final PropertyDirection FACING = PropertyDirection.create("facing", EnumFacing.Plane.HORIZONTAL);
    public static final PropertyBool ON = PropertyBool.create("on");
    public static final PropertyBool POWERED = PropertyBool.create("powered");
    public static final PropertyEnum<Conn> V = PropertyEnum.create("v", Conn.class);
    public static final PropertyEnum<Conn> H = PropertyEnum.create("h", Conn.class);
    public static final PropertyBool N = PropertyBool.create("north"), E = PropertyBool.create("east"),
            S = PropertyBool.create("south"), W = PropertyBool.create("west");
    public static final PropertyEnum<Shape> SHAPE = PropertyEnum.create("shape", Shape.class);
    public static final PropertyInteger LEVEL = PropertyInteger.create("level", 0, 3);
    public static final PropertyInteger RAIL = PropertyInteger.create("rail", 0, 3);

    private static PBDef pending;
    public final PBDef def;

    public static CCBlock make(PBDef d) { pending = d; try { return new CCBlock(d); } finally { pending = null; } }

    private CCBlock(PBDef d) {
        super(material(d.sound));
        this.def = d;
        setHardness(d.hard);
        setResistance(d.hard * 3);
        setSoundType(sound(d.sound));
        if (d.gutter) setTickRandomly(true);
        IBlockState s = blockState.getBaseState().withProperty(FACING, EnumFacing.NORTH);
        if (d.on != null) s = s.withProperty(ON, d.onDefault).withProperty(POWERED, false);
        setDefaultState(s);
        if (d.full) setLightOpacity(0);
    }

    static Material material(String s) {
        switch (s) {
            case "stone": return Material.ROCK;
            case "metal": return Material.IRON;
            case "glass": return Material.GLASS;
            case "cloth": return Material.CLOTH;
            case "plant": return Material.PLANTS;
            case "snow": return Material.CRAFTED_SNOW;
            case "web": return Material.WEB;
            default: return Material.WOOD;
        }
    }
    static SoundType sound(String s) {
        switch (s) {
            case "stone": return SoundType.STONE;
            case "metal": return SoundType.METAL;
            case "glass": return SoundType.GLASS;
            case "cloth": case "web": return SoundType.CLOTH;
            case "plant": return SoundType.PLANT;
            case "snow": return SoundType.SNOW;
            default: return SoundType.WOOD;
        }
    }

    @Override
    protected BlockStateContainer createBlockState() {
        PBDef d = pending;
        List<IProperty<?>> p = new ArrayList<>();
        p.add(FACING);
        if (d.on != null) { p.add(ON); p.add(POWERED); }
        if (d.v) p.add(V);
        if (d.h != null) p.add(H);
        if (d.c4) { p.add(N); p.add(E); p.add(S); p.add(W); }
        if (d.roof) p.add(SHAPE);
        if (d.gutter) p.add(LEVEL);
        if (d.rail) p.add(RAIL);
        return new BlockStateContainer(this, p.toArray(new IProperty[0]));
    }

    @Override
    public IBlockState getStateFromMeta(int meta) {
        IBlockState s = getDefaultState().withProperty(FACING, EnumFacing.getHorizontal(meta & 3));
        if (def.on != null) s = s.withProperty(ON, (meta & 4) != 0).withProperty(POWERED, (meta & 8) != 0);
        if (def.gutter) s = s.withProperty(LEVEL, meta >> 2);
        if (def.rail) s = s.withProperty(RAIL, meta >> 2);
        return s;
    }

    @Override
    public int getMetaFromState(IBlockState s) {
        int m = s.getValue(FACING).getHorizontalIndex();
        if (def.on != null) m |= (s.getValue(ON) ? 4 : 0) | (s.getValue(POWERED) ? 8 : 0);
        if (def.gutter) m |= s.getValue(LEVEL) << 2;
        if (def.rail) m |= s.getValue(RAIL) << 2;
        return m;
    }

    // ---------------------------------------------------------------- shape / connections
    private boolean same(IBlockState o, EnumFacing f) { return o.getBlock() == this && o.getValue(FACING) == f; }

    /** world direction of model-space west (x=0) and north (z=0) sides */
    static EnumFacing modelWest(EnumFacing f) { return f.rotateYCCW(); }

    @Override
    public IBlockState getActualState(IBlockState s, IBlockAccess w, BlockPos pos) {
        EnumFacing f = s.getValue(FACING);
        if (def.v) s = s.withProperty(V, Conn.of(same(w.getBlockState(pos.down()), f), same(w.getBlockState(pos.up()), f)));
        if (def.h != null) {
            EnumFacing neg = "z".equals(def.h) ? f : modelWest(f);
            s = s.withProperty(H, Conn.of(same(w.getBlockState(pos.offset(neg)), f), same(w.getBlockState(pos.offset(neg.getOpposite())), f)));
        }
        if (def.c4) {
            s = s.withProperty(N, w.getBlockState(pos.north()).getBlock() == this).withProperty(E, w.getBlockState(pos.east()).getBlock() == this)
                 .withProperty(S, w.getBlockState(pos.south()).getBlock() == this).withProperty(W, w.getBlockState(pos.west()).getBlock() == this);
        }
        if (def.roof) s = s.withProperty(SHAPE, roofShape(s, w, pos));
        return s;
    }

    private static boolean isRoof(IBlockState s) { return s.getBlock() instanceof CCBlock && ((CCBlock) s.getBlock()).def.roof; }

    private static Shape roofShape(IBlockState s, IBlockAccess w, BlockPos pos) {
        EnumFacing f = s.getValue(FACING);
        IBlockState back = w.getBlockState(pos.offset(f));
        if (isRoof(back)) {
            EnumFacing f1 = back.getValue(FACING);
            if (f1.getAxis() != f.getAxis() && differs(s, w, pos, f1.getOpposite()))
                return f1 == f.rotateYCCW() ? Shape.OUTER_LEFT : Shape.OUTER_RIGHT;
        }
        IBlockState front = w.getBlockState(pos.offset(f.getOpposite()));
        if (isRoof(front)) {
            EnumFacing f2 = front.getValue(FACING);
            if (f2.getAxis() != f.getAxis() && differs(s, w, pos, f2))
                return f2 == f.rotateYCCW() ? Shape.INNER_LEFT : Shape.INNER_RIGHT;
        }
        return Shape.STRAIGHT;
    }

    private static boolean differs(IBlockState s, IBlockAccess w, BlockPos pos, EnumFacing side) {
        IBlockState o = w.getBlockState(pos.offset(side));
        return !isRoof(o) || o.getValue(FACING) != s.getValue(FACING);
    }

    // ---------------------------------------------------------------- boxes
    /** y-rotation (degrees clockwise from above) the blockstate applies, mirrored here for boxes. */
    int rotation(IBlockState s) {
        EnumFacing f = s.getValue(FACING);
        if (def.c4) return 0;
        if (def.roof || "player".equals(def.pf)) {
            boolean left = def.roof && (s.getValue(SHAPE) == Shape.INNER_LEFT || s.getValue(SHAPE) == Shape.OUTER_LEFT);
            int base = f == EnumFacing.EAST ? 0 : f == EnumFacing.SOUTH ? 90 : f == EnumFacing.WEST ? 180 : 270;
            return left ? (base + 270) % 360 : base;
        }
        return f == EnumFacing.NORTH ? 0 : f == EnumFacing.EAST ? 90 : f == EnumFacing.SOUTH ? 180 : 270;
    }

    String boxKey(IBlockState s) {
        if (def.roof) { Shape sh = s.getValue(SHAPE); return sh == Shape.STRAIGHT ? "straight" : sh.getName().startsWith("inner") ? "inner" : "outer"; }
        if (def.on != null && s.getValue(ON) && def.boxes.containsKey("on")) return "on";
        return "d";
    }

    List<AxisAlignedBB> boxes(IBlockState s) {
        double[][] b = def.boxes.get(boxKey(s));
        if (b == null) b = def.boxes.get("d");
        List<AxisAlignedBB> out = new ArrayList<>();
        if (b == null) { out.add(FULL_BLOCK_AABB); return out; }
        int r = rotation(s);
        for (double[] x : b) out.add(rot(new AxisAlignedBB(x[0], x[1], x[2], x[3], x[4], x[5]), r));
        return out;
    }

    static AxisAlignedBB rot(AxisAlignedBB a, int deg) {
        for (int i = 0; i < deg / 90; i++) a = new AxisAlignedBB(1 - a.maxZ, a.minY, a.minX, 1 - a.minZ, a.maxY, a.maxX);
        return a;
    }

    @Override
    public AxisAlignedBB getBoundingBox(IBlockState s, IBlockAccess w, BlockPos pos) {
        if (def.full) return FULL_BLOCK_AABB;
        List<AxisAlignedBB> l = boxes(s.getActualState(w, pos));
        AxisAlignedBB u = l.get(0);
        for (AxisAlignedBB a : l) u = u.union(a);
        return u;
    }

    @Override
    public void addCollisionBoxToList(IBlockState s, World w, BlockPos pos, AxisAlignedBB ent, List<AxisAlignedBB> list, Entity e, boolean actual) {
        if (def.passable || def.web) return;
        if (def.full) { addCollisionBoxToList(pos, ent, list, FULL_BLOCK_AABB); return; }
        for (AxisAlignedBB a : boxes(s.getActualState(w, pos))) addCollisionBoxToList(pos, ent, list, a);
    }

    @Override
    public AxisAlignedBB getCollisionBoundingBox(IBlockState s, IBlockAccess w, BlockPos pos) {
        return def.passable || def.web ? NULL_AABB : super.getCollisionBoundingBox(s, w, pos);
    }

    @Override public boolean isOpaqueCube(IBlockState s) { return false; }
    @Override public boolean isTopSolid(IBlockState s) { return def.full || def.topSolid; }
    @Override public boolean isSideSolid(IBlockState s, IBlockAccess w, BlockPos pos, EnumFacing side) { return def.full || (def.topSolid && side == EnumFacing.UP); }
    @Override public boolean isFullCube(IBlockState s) { return def.full; }
    @Override public boolean isPassable(IBlockAccess w, BlockPos pos) { return def.passable || def.web; }

    @Override
    public BlockFaceShape getBlockFaceShape(IBlockAccess w, IBlockState s, BlockPos pos, EnumFacing side) {
        return def.full || (def.topSolid && side == EnumFacing.UP) ? BlockFaceShape.SOLID : BlockFaceShape.UNDEFINED;
    }

    @SideOnly(Side.CLIENT)
    @Override
    public BlockRenderLayer getBlockLayer() {
        return "translucent".equals(def.layer) ? BlockRenderLayer.TRANSLUCENT : "solid".equals(def.layer) ? BlockRenderLayer.SOLID : BlockRenderLayer.CUTOUT;
    }

    @SideOnly(Side.CLIENT)
    @Override
    public boolean shouldSideBeRendered(IBlockState s, IBlockAccess w, BlockPos pos, EnumFacing side) {
        if (def.full && "glass".equals(def.sound) && w.getBlockState(pos.offset(side)).getBlock() == this) return false;
        return super.shouldSideBeRendered(s, w, pos, side);
    }

    @Override
    public int getLightValue(IBlockState s, IBlockAccess w, BlockPos pos) {
        if (def.light == 0) return 0;
        if ("lit".equals(def.on)) return s.getValue(ON) ? def.light : 0;
        return def.light;
    }

    // ---------------------------------------------------------------- placement
    @Override
    public IBlockState getStateForPlacement(World w, BlockPos pos, EnumFacing side, float hx, float hy, float hz, int meta, EntityLivingBase placer) {
        EnumFacing f;
        if ("player".equals(def.pf)) f = placer.getHorizontalFacing();
        else if ("wall".equals(def.pf) && side.getAxis().isHorizontal()) f = side;
        else f = placer.getHorizontalFacing().getOpposite();
        IBlockState s = getDefaultState().withProperty(FACING, f);
        if (def.on != null && w.isBlockPowered(pos)) s = s.withProperty(ON, true).withProperty(POWERED, true);
        return s;
    }

    // ---------------------------------------------------------------- interaction
    @Override
    public boolean onBlockActivated(World w, BlockPos pos, IBlockState s, EntityPlayer p, EnumHand hand, EnumFacing side, float hx, float hy, float hz) {
        ItemStack held = p.getHeldItem(hand);
        if (def.rail && held.getItem() == Items.SHEARS) {
            if (!w.isRemote) {
                w.setBlockState(pos, s.cycleProperty(RAIL), 3);
                w.playSound(null, pos, SoundEvents.ENTITY_SHEEP_SHEAR, SoundCategory.BLOCKS, 0.6f, 1.2f);
            }
            return true;
        }
        if (def.gutter) return gutter(w, pos, s, p, hand, held);
        if (def.sink && (held.getItem() == Items.BUCKET || held.getItem() == Items.GLASS_BOTTLE)) {
            if (!w.isRemote) {
                ItemStack out = held.getItem() == Items.BUCKET ? new ItemStack(Items.WATER_BUCKET) : PotionUtils.addPotionToItemStack(new ItemStack(Items.POTIONITEM), PotionTypes.WATER);
                give(p, hand, held, out);
                w.playSound(null, pos, SoundEvents.ITEM_BUCKET_FILL, SoundCategory.BLOCKS, 1f, 1f);
            }
            return true;
        }
        if (def.bell) {
            w.playSound(p, pos, SoundEvents.BLOCK_NOTE_BELL, SoundCategory.BLOCKS, 1f, 0.8f + w.rand.nextFloat() * 0.6f);
            if (def.on == null) return true;
        }
        if (def.store > 0 && !p.isSneaking()) {
            if (!w.isRemote) {
                TileEntity te = w.getTileEntity(pos);
                if (te instanceof IInventory) p.displayGUIChest((IInventory) te);
            }
            return true;
        }
        if (def.seatY >= 0 && !p.isSneaking() && !(held.getItem() instanceof ItemBlock)) {
            if (!w.isRemote) EntitySeat.sit(w, pos, def.seatY, p);
            return true;
        }
        if (def.on != null && !(held.getItem() instanceof ItemBlock)) {
            if (!w.isRemote) setRun(w, pos, s, !s.getValue(ON), null);
            return true;
        }
        return false;
    }

    private static void give(EntityPlayer p, EnumHand hand, ItemStack held, ItemStack out) {
        if (p.capabilities.isCreativeMode) { if (!p.inventory.addItemStackToInventory(out)) p.dropItem(out, false); return; }
        held.shrink(1);
        if (held.isEmpty()) p.setHeldItem(hand, out);
        else if (!p.inventory.addItemStackToInventory(out)) p.dropItem(out, false);
    }

    private boolean gutter(World w, BlockPos pos, IBlockState s, EntityPlayer p, EnumHand hand, ItemStack held) {
        int lv = s.getValue(LEVEL);
        if (held.getItem() == Items.GLASS_BOTTLE && lv > 0) {
            if (!w.isRemote) {
                give(p, hand, held, PotionUtils.addPotionToItemStack(new ItemStack(Items.POTIONITEM), PotionTypes.WATER));
                w.setBlockState(pos, s.withProperty(LEVEL, lv - 1), 3);
                w.playSound(null, pos, SoundEvents.ITEM_BOTTLE_FILL, SoundCategory.BLOCKS, 1f, 1f);
            }
            return true;
        }
        if (held.getItem() == Items.BUCKET && lv == 3) {
            if (!w.isRemote) {
                give(p, hand, held, new ItemStack(Items.WATER_BUCKET));
                w.setBlockState(pos, s.withProperty(LEVEL, 0), 3);
                w.playSound(null, pos, SoundEvents.ITEM_BUCKET_FILL, SoundCategory.BLOCKS, 1f, 1f);
            }
            return true;
        }
        if (held.getItem() == Items.WATER_BUCKET && lv < 3) {
            if (!w.isRemote) {
                if (!p.capabilities.isCreativeMode) p.setHeldItem(hand, new ItemStack(Items.BUCKET));
                w.setBlockState(pos, s.withProperty(LEVEL, 3), 3);
                w.playSound(null, pos, SoundEvents.ITEM_BUCKET_EMPTY, SoundCategory.BLOCKS, 1f, 1f);
            }
            return true;
        }
        return false;
    }

    /** Sets ON for this block and every connected block of the same kind (a whole window, lamp post, shutter column). */
    void setRun(World w, BlockPos start, IBlockState s0, boolean on, Boolean powered) {
        EnumFacing f = s0.getValue(FACING);
        Deque<BlockPos> q = new ArrayDeque<>();
        Set<BlockPos> seen = new HashSet<>();
        q.add(start);
        seen.add(start);
        List<EnumFacing> dirs = new ArrayList<>();
        if (def.v) { dirs.add(EnumFacing.UP); dirs.add(EnumFacing.DOWN); }
        if (def.h != null) { EnumFacing a = "z".equals(def.h) ? f : modelWest(f); dirs.add(a); dirs.add(a.getOpposite()); }
        while (!q.isEmpty() && seen.size() < 64) {
            BlockPos p = q.poll();
            IBlockState s = w.getBlockState(p);
            IBlockState n = s.withProperty(ON, on);
            if (powered != null) n = n.withProperty(POWERED, powered);
            w.setBlockState(p, n, 3);
            for (EnumFacing d : dirs) {
                BlockPos o = p.offset(d);
                if (!seen.contains(o) && same(w.getBlockState(o), f)) { seen.add(o); q.add(o); }
            }
        }
        SoundEvent snd = "open".equals(def.on)
                ? ("metal".equals(def.sound) ? (on ? SoundEvents.BLOCK_IRON_TRAPDOOR_OPEN : SoundEvents.BLOCK_IRON_TRAPDOOR_CLOSE)
                : "cloth".equals(def.sound) ? SoundEvents.BLOCK_CLOTH_PLACE
                : (on ? SoundEvents.BLOCK_WOODEN_TRAPDOOR_OPEN : SoundEvents.BLOCK_WOODEN_TRAPDOOR_CLOSE))
                : SoundEvents.BLOCK_LEVER_CLICK;
        w.playSound(null, start, snd, SoundCategory.BLOCKS, 0.7f, on ? 1.1f : 0.9f);
    }

    @Override
    public void neighborChanged(IBlockState s, World w, BlockPos pos, Block b, BlockPos from) {
        if (def.on == null || w.isRemote) return;
        boolean pw = w.isBlockPowered(pos);
        if (pw != s.getValue(POWERED)) setRun(w, pos, s, pw, pw);
    }

    @Override
    public void randomTick(World w, BlockPos pos, IBlockState s, Random r) {
        if (!def.gutter) return;
        int lv = s.getValue(LEVEL);
        if (w.isRainingAt(pos.up()) && lv < 3) w.setBlockState(pos, s.withProperty(LEVEL, lv + 1), 3);
        else if (!w.isRaining() && lv > 0 && r.nextInt(4) == 0) w.setBlockState(pos, s.withProperty(LEVEL, lv - 1), 3);
    }

    @Override
    public void onEntityCollidedWithBlock(World w, BlockPos pos, IBlockState s, Entity e) {
        if (def.web) e.setInWeb();
    }

    @SideOnly(Side.CLIENT)
    @Override
    public void randomDisplayTick(IBlockState s, World w, BlockPos pos, Random r) {
        if (def.particle == null || def.flames.length == 0) return;
        if (def.on != null && !s.getValue(ON)) return;
        EnumParticleTypes t = "flame".equals(def.particle) ? EnumParticleTypes.FLAME : "soul".equals(def.particle) ? EnumParticleTypes.SPELL_WITCH
                : "drip".equals(def.particle) ? EnumParticleTypes.DRIP_WATER : "witch".equals(def.particle) ? EnumParticleTypes.SPELL_WITCH : EnumParticleTypes.END_ROD;
        if (t == EnumParticleTypes.DRIP_WATER && r.nextInt(4) != 0) return;
        int deg = rotation(s);
        for (double[] p : def.flames) {
            AxisAlignedBB a = rot(new AxisAlignedBB(p[0], p[1], p[2], p[0], p[1], p[2]), deg);
            double x = pos.getX() + a.minX, y = pos.getY() + a.minY, z = pos.getZ() + a.minZ;
            w.spawnParticle(t, x, y, z, 0, t == EnumParticleTypes.SPELL_WITCH ? 0.5 : 0, 0);
            if (t == EnumParticleTypes.FLAME && r.nextInt(3) == 0) w.spawnParticle(EnumParticleTypes.SMOKE_NORMAL, x, y, z, 0, 0, 0);
        }
    }

    // ---------------------------------------------------------------- storage
    @Override public boolean hasTileEntity(IBlockState s) { return def.store > 0; }
    @Override public TileEntity createTileEntity(World w, IBlockState s) { return def.store > 0 ? new TileStore(def.store) : null; }

    @Override
    public void breakBlock(World w, BlockPos pos, IBlockState s) {
        TileEntity te = w.getTileEntity(pos);
        if (te instanceof IInventory) InventoryHelper.dropInventoryItems(w, pos, (IInventory) te);
        super.breakBlock(w, pos, s);
    }
}
