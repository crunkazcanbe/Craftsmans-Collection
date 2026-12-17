package com.dogpound.craftsman;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;

import java.util.HashMap;
import java.util.Map;

/** One block definition from assets/craftsman/cc_blocks.json (written by tools/gen.py). */
public class PBDef {
    public String id, kind, sound, tab, on, pf, layer, particle, h;
    public float hard, seatY = -1;
    public int light, store;
    public boolean v, c4, roof, rail, gutter, web, bell, sink, full, passable, onDefault, mirrorBoxes, topSolid;
    public double[][] flames = new double[0][];
    public final Map<String, double[][]> boxes = new HashMap<>();

    static PBDef parse(JsonObject o) {
        PBDef d = new PBDef();
        d.id = s(o, "id", null);
        d.kind = s(o, "kind", "block");
        d.sound = s(o, "sound", "wood");
        d.tab = s(o, "tab", "furniture");
        d.on = s(o, "on", null);
        d.pf = s(o, "pf", "face");
        d.layer = s(o, "layer", "cutout");
        d.particle = s(o, "particle", null);
        d.h = s(o, "h", null);
        d.hard = o.has("hard") ? o.get("hard").getAsFloat() : 1.5f;
        d.seatY = o.has("seat") ? o.get("seat").getAsFloat() : -1;
        d.light = o.has("light") ? o.get("light").getAsInt() : 0;
        d.store = o.has("store") ? o.get("store").getAsInt() : 0;
        d.v = b(o, "v"); d.c4 = b(o, "c4"); d.roof = b(o, "roof"); d.rail = b(o, "rail");
        d.gutter = b(o, "gutter"); d.web = b(o, "web"); d.bell = b(o, "bell"); d.sink = b(o, "sink");
        d.full = b(o, "full"); d.passable = b(o, "passable"); d.onDefault = b(o, "onDefault"); d.topSolid = b(o, "topSolid");
        if (o.has("flames")) d.flames = arr(o.getAsJsonArray("flames"));
        if (o.has("boxes")) for (Map.Entry<String, JsonElement> e : o.getAsJsonObject("boxes").entrySet())
            d.boxes.put(e.getKey(), arr(e.getValue().getAsJsonArray()));
        return d;
    }

    private static String s(JsonObject o, String k, String def) { return o.has(k) ? o.get(k).getAsString() : def; }
    private static boolean b(JsonObject o, String k) { return o.has(k) && o.get(k).getAsBoolean(); }
    private static double[][] arr(JsonArray a) {
        double[][] r = new double[a.size()][];
        for (int i = 0; i < a.size(); i++) {
            JsonArray x = a.get(i).getAsJsonArray();
            r[i] = new double[x.size()];
            for (int j = 0; j < x.size(); j++) r[i][j] = x.get(j).getAsDouble() / 16.0;
        }
        return r;
    }
}
