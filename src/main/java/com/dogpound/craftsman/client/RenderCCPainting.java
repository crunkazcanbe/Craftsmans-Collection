package com.dogpound.craftsman.client;

import com.dogpound.craftsman.EntityCCPainting;
import net.minecraft.client.renderer.BufferBuilder;
import net.minecraft.client.renderer.GlStateManager;
import net.minecraft.client.renderer.OpenGlHelper;
import net.minecraft.client.renderer.Tessellator;
import net.minecraft.client.renderer.entity.Render;
import net.minecraft.client.renderer.entity.RenderManager;
import net.minecraft.client.renderer.vertex.DefaultVertexFormats;
import net.minecraft.util.ResourceLocation;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.MathHelper;

public class RenderCCPainting extends Render<EntityCCPainting> {
    private static final ResourceLocation BACK = new ResourceLocation("craftsman", "textures/painting/back.png");

    public RenderCCPainting(RenderManager m) { super(m); }

    @Override
    public void doRender(EntityCCPainting e, double x, double y, double z, float yaw, float pt) {
        GlStateManager.pushMatrix();
        GlStateManager.translate(x, y, z);
        GlStateManager.rotate(180f - yaw, 0f, 1f, 0f);
        GlStateManager.enableRescaleNormal();
        float s = 0.0625f;
        GlStateManager.scale(s, s, s);
        int w = e.getWidthPixels(), h = e.getHeightPixels();
        light(e, w, h);
        float x0 = -w / 2f, y0 = -h / 2f, x1 = w / 2f, y1 = h / 2f;
        Tessellator t = Tessellator.getInstance();
        BufferBuilder b = t.getBuffer();
        bindTexture(BACK);
        b.begin(7, DefaultVertexFormats.POSITION_TEX_NORMAL);
        quad(b, x1, y1, x0, y1, x0, y0, x1, y0, 0.5f, 0, 0, w / 16f, h / 16f, 0, 0, 1);       // back
        b.pos(x0, y1, -0.5).tex(0, 0).normal(0, 1, 0).endVertex(); b.pos(x1, y1, -0.5).tex(w / 16f, 0).normal(0, 1, 0).endVertex();
        b.pos(x1, y1, 0.5).tex(w / 16f, 1 / 16f).normal(0, 1, 0).endVertex(); b.pos(x0, y1, 0.5).tex(0, 1 / 16f).normal(0, 1, 0).endVertex();
        b.pos(x0, y0, 0.5).tex(0, 0).normal(0, -1, 0).endVertex(); b.pos(x1, y0, 0.5).tex(w / 16f, 0).normal(0, -1, 0).endVertex();
        b.pos(x1, y0, -0.5).tex(w / 16f, 1 / 16f).normal(0, -1, 0).endVertex(); b.pos(x0, y0, -0.5).tex(0, 1 / 16f).normal(0, -1, 0).endVertex();
        b.pos(x0, y0, -0.5).tex(0, 0).normal(-1, 0, 0).endVertex(); b.pos(x0, y0, 0.5).tex(1 / 16f, 0).normal(-1, 0, 0).endVertex();
        b.pos(x0, y1, 0.5).tex(1 / 16f, h / 16f).normal(-1, 0, 0).endVertex(); b.pos(x0, y1, -0.5).tex(0, h / 16f).normal(-1, 0, 0).endVertex();
        b.pos(x1, y1, -0.5).tex(0, 0).normal(1, 0, 0).endVertex(); b.pos(x1, y1, 0.5).tex(1 / 16f, 0).normal(1, 0, 0).endVertex();
        b.pos(x1, y0, 0.5).tex(1 / 16f, h / 16f).normal(1, 0, 0).endVertex(); b.pos(x1, y0, -0.5).tex(0, h / 16f).normal(1, 0, 0).endVertex();
        t.draw();
        bindTexture(getEntityTexture(e));
        b.begin(7, DefaultVertexFormats.POSITION_TEX_NORMAL);
        b.pos(x1, y0, -0.5).tex(0, 1).normal(0, 0, -1).endVertex();
        b.pos(x0, y0, -0.5).tex(1, 1).normal(0, 0, -1).endVertex();
        b.pos(x0, y1, -0.5).tex(1, 0).normal(0, 0, -1).endVertex();
        b.pos(x1, y1, -0.5).tex(0, 0).normal(0, 0, -1).endVertex();
        t.draw();
        GlStateManager.disableRescaleNormal();
        GlStateManager.popMatrix();
        super.doRender(e, x, y, z, yaw, pt);
    }

    private static void quad(BufferBuilder b, float ax, float ay, float bx, float by, float cx, float cy, float dx, float dy, float z,
                             float u0, float v0, float u1, float v1, float nx, float ny, float nz) {
        b.pos(ax, ay, z).tex(u1, v0).normal(nx, ny, nz).endVertex();
        b.pos(bx, by, z).tex(u0, v0).normal(nx, ny, nz).endVertex();
        b.pos(cx, cy, z).tex(u0, v1).normal(nx, ny, nz).endVertex();
        b.pos(dx, dy, z).tex(u1, v1).normal(nx, ny, nz).endVertex();
    }

    private void light(EntityCCPainting e, int w, int h) {
        int bx = MathHelper.floor(e.posX), by = MathHelper.floor(e.posY), bz = MathHelper.floor(e.posZ);
        int l = e.world.getCombinedLight(new BlockPos(bx, by, bz), 0);
        OpenGlHelper.setLightmapTextureCoords(OpenGlHelper.lightmapTexUnit, l % 65536, l / 65536f);
        GlStateManager.color(1f, 1f, 1f);
    }

    @Override
    protected ResourceLocation getEntityTexture(EntityCCPainting e) {
        return new ResourceLocation("craftsman", "textures/painting/" + EntityCCPainting.ARTS.get(e.art)[0] + ".png");
    }
}
