// Render the README's easing panel to an RGB24 stream for FFmpeg.
// Compile as C++17. See tools/README.md for build and encoding commands.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <iostream>
#include <string>
#include <vector>

#if __has_include(<cairo/cairo.h>)
#include <cairo/cairo.h>
#else
// Minimal Cairo 1.x C ABI for Linux render workers with only libcairo.so.2.
struct cairo_t;
struct cairo_surface_t;
struct cairo_pattern_t;
struct cairo_text_extents_t {
    double x_bearing, y_bearing, width, height, x_advance, y_advance;
};
enum cairo_format_t { CAIRO_FORMAT_RGB24 = 1 };
enum cairo_font_slant_t { CAIRO_FONT_SLANT_NORMAL = 0 };
enum cairo_font_weight_t { CAIRO_FONT_WEIGHT_NORMAL = 0, CAIRO_FONT_WEIGHT_BOLD = 1 };
enum cairo_line_cap_t { CAIRO_LINE_CAP_ROUND = 1 };
enum cairo_line_join_t { CAIRO_LINE_JOIN_ROUND = 1 };
extern "C" {
    cairo_surface_t* cairo_image_surface_create_for_data(unsigned char*, cairo_format_t, int, int, int);
    cairo_t* cairo_create(cairo_surface_t*);
    void cairo_surface_destroy(cairo_surface_t*);
    void cairo_destroy(cairo_t*);
    void cairo_surface_flush(cairo_surface_t*);
    int cairo_status(cairo_t*);
    void cairo_set_source_rgba(cairo_t*, double, double, double, double);
    void cairo_new_path(cairo_t*);
    void cairo_arc(cairo_t*, double, double, double, double, double);
    void cairo_fill(cairo_t*);
    void cairo_paint(cairo_t*);
    void cairo_stroke(cairo_t*);
    void cairo_set_line_width(cairo_t*, double);
    void cairo_move_to(cairo_t*, double, double);
    void cairo_line_to(cairo_t*, double, double);
    void cairo_select_font_face(cairo_t*, const char*, cairo_font_slant_t, cairo_font_weight_t);
    void cairo_set_font_size(cairo_t*, double);
    void cairo_show_text(cairo_t*, const char*);
    void cairo_text_extents(cairo_t*, const char*, cairo_text_extents_t*);
    void cairo_save(cairo_t*);
    void cairo_restore(cairo_t*);
    void cairo_translate(cairo_t*, double, double);
    void cairo_scale(cairo_t*, double, double);
    void cairo_rectangle(cairo_t*, double, double, double, double);
    cairo_pattern_t* cairo_pattern_create_linear(double, double, double, double);
    cairo_pattern_t* cairo_pattern_create_radial(double, double, double, double, double, double);
    void cairo_pattern_add_color_stop_rgba(cairo_pattern_t*, double, double, double, double, double);
    void cairo_pattern_destroy(cairo_pattern_t*);
    void cairo_set_source(cairo_t*, cairo_pattern_t*);
    void cairo_set_line_cap(cairo_t*, cairo_line_cap_t);
    void cairo_set_line_join(cairo_t*, cairo_line_join_t);
}
#endif

using namespace std;

struct Curve {
    const char* name;
    double x1, y1, x2, y2;
    int tint;

    // Each axis of a cubic Bezier with fixed endpoints 0 and 1.
    static double axis(double u, double p, double q) {
        double v = 1 - u;
        return (3 * v * v * p + 3 * v * u * q + u * u) * u;
    }

    double progress(double time) const {
        if (time == 0 || time == 1) return time;
        // Invert x(u) before reading y(u). Leave the result unclamped so
        // anticipation and overshoot can travel outside the reference range.
        double low = 0, high = 1;
        for (int i = 0; i < 32; ++i) {
            double mid = (low + high) / 2;
            if (axis(mid, x1, x2) < time) low = mid;
            else high = mid;
        }
        return axis((low + high) / 2, y1, y2);
    }
};

// Linear is the baseline. The other rows match section 3.1.3 of the guide.
constexpr Curve curves[] = {
    {"Linear",            0,     0,     1,     1,     0xaabcd9},
    {"Out",               0,     0,     0.58,  1,     0x60deff},
    {"In",                0.42,  0,     1,     1,     0x8aaaff},
    {"In Out Quart-like", 0.77,  0,     0.175, 1,     0xbe8bff},
    {"Out Quart",         0.165, 0.84,  0.44,  1,     0x55efdb},
    {"Overshoot Out",     0.175, 0.885, 0.32,  1.275, 0xed94ff},
    {"Snappy Out",        0.19,  1,     0.22,  1,     0x64ceff},
    {"Anticipate",        0.36, -0.18,  0.66,  1,     0xffa9be},
};

class Panel {
    static constexpr int width = 960, height = 1040;
    static constexpr double pi = 3.141592653589793;
    static constexpr int white = 0xf5f6ff;
    vector<uint32_t> pixels = vector<uint32_t>(4 * width * height);
    cairo_surface_t* surface = cairo_image_surface_create_for_data(
        reinterpret_cast<unsigned char*>(pixels.data()), CAIRO_FORMAT_RGB24,
        width * 2, height * 2, width * 8);
    cairo_t* c = cairo_create(surface);

    void color(int rgb, double alpha = 1) {
        cairo_set_source_rgba(c, (rgb >> 16) / 255., ((rgb >> 8) & 255) / 255.,
                              (rgb & 255) / 255., alpha);
    }

    void stop(cairo_pattern_t* g, double t, int rgb, double alpha = 1) {
        cairo_pattern_add_color_stop_rgba(g, t, (rgb >> 16) / 255.,
            ((rgb >> 8) & 255) / 255., (rgb & 255) / 255., alpha);
    }

    void use(cairo_pattern_t* g) {
        cairo_set_source(c, g);
        cairo_pattern_destroy(g);
    }

    void gradient(double x, double y, double endX, double endY, int first, int mid, int last = -1) {
        auto* g = cairo_pattern_create_linear(x, y, endX, endY);
        stop(g, 0, first);
        stop(g, last < 0 ? 1 : 0.53, mid);
        if (last >= 0) stop(g, 1, last);
        use(g);
    }

    void glow(double x, double y, double r, int rgb, double alpha, double aspect = 1) {
        cairo_save(c);
        cairo_translate(c, x, y);
        cairo_scale(c, 1, aspect);
        auto* g = cairo_pattern_create_radial(0, 0, 0, 0, 0, r);
        stop(g, 0, rgb, alpha);
        stop(g, 0.52, rgb, alpha * 0.38);
        stop(g, 1, rgb, 0);
        use(g);
        cairo_rectangle(c, -r, -r, r * 2, r * 2);
        cairo_fill(c);
        cairo_restore(c);
    }

    void line(double x, double y, double xx, double yy, double weight = 1) {
        cairo_move_to(c, x, y);
        cairo_line_to(c, xx, yy);
        cairo_set_line_width(c, weight);
        cairo_stroke(c);
    }

    void disk(double x, double y, double r) {
        cairo_new_path(c);
        cairo_arc(c, x, y, r, 0, 2 * pi);
        cairo_fill(c);
    }

    void card(int inset, int rgb) {
        double r = 16 - inset;
        color(rgb);
        cairo_new_path(c);
        cairo_arc(c, 432, 16, r, -pi/2, 0);
        cairo_arc(c, 432, 201, r, 0, pi/2);
        cairo_arc(c, 16, 201, r, pi/2, pi);
        cairo_arc(c, 16, 16, r, pi, pi*1.5);
        cairo_fill(c);
    }

    void label(double x, double y, const string& value, double size, double spacing, int rgb = -1) {
        bool mono = rgb >= 0;
        if (mono) color(rgb);
        cairo_select_font_face(c, mono ? "DM Mono" : "DM Sans", CAIRO_FONT_SLANT_NORMAL,
                               mono ? CAIRO_FONT_WEIGHT_NORMAL : CAIRO_FONT_WEIGHT_BOLD);
        cairo_set_font_size(c, size);
        for (char letter : value) {
            char glyph[] = {letter, 0};
            cairo_text_extents_t extents;
            cairo_move_to(c, x, y);
            cairo_show_text(c, glyph);
            cairo_text_extents(c, glyph, &extents);
            x += extents.x_advance + spacing;
        }
    }

    void sphere(double x, double y, double r, int tint) {
        glow(x, y, r * 2.7, tint, 0.37);
        auto* g = cairo_pattern_create_radial(x - 0.32*r, y - 0.48*r, 0, x, y, r);
        stop(g, 0, 0xffffff);
        stop(g, 0.21, 0xe3f8ff);
        stop(g, 0.47, tint);
        stop(g, 0.74, 0x3e2eca);
        stop(g, 0.91, tint);
        stop(g, 1, white);
        use(g);
        disk(x, y, r);
        color(white, 0.85);
        cairo_arc(c, x, y, r, 0, 2*pi);
        cairo_set_line_width(c, 0.86);
        cairo_stroke(c);
        color(white, 0.94);
        disk(x - 0.34*r, y - 0.44*r, r * 0.15);
    }

    void plot(int index, double time) {
        const auto& f = curves[index];
        double progress = f.progress(time);
        cairo_save(c);
        cairo_translate(c, 24 + index%2 * 464, 104 + index/2 * 231);
        card(0, 0x343758);
        card(1, 0x10132b);
        glow(320, 115, 153, f.tint, 0.052, 0.6);
        color(white);
        label(21, 36, f.name, 25, -0.85);
        char value[30];
        snprintf(value, sizeof(value), "%.1f%%", progress * 100);
        label(425 - 12.2 * string(value).size(), 35, value, 19, 0.38, f.tint);

        constexpr int x = 39, y = 157, w = 335, h = 91;
        for (int k = 0; k <= 4; ++k) {
            color(0x404268, k%4 == 0 ? 0.96 : 0.51);
            line(x, y-h*k*0.25, x+w, y-h*k*0.25);
            line(x+w*k*0.25, y, x+w*k*0.25, y-h);
        }
        if (index) {
            color(0x6f779b, 0.54);
            line(x, y, x+w, y-h, 1.35);
        }
        for (int k = 0; k < 2; ++k) label(18, y-k*h+5, to_string(k), 13, 0, 0xb2b6d9);
        color(f.tint, 0.85);
        for (int k = 0; k <= 180; ++k) {
            double u = k / 180.;
            double px = x + w * Curve::axis(u, f.x1, f.x2);
            double py = y - h * Curve::axis(u, f.y1, f.y2);
            if (k) cairo_line_to(c, px, py);
            else cairo_move_to(c, px, py);
        }
        cairo_set_line_width(c, 3.1);
        cairo_stroke(c);
        double mx = x + w*time, my = y - h*progress, pos = x + w*progress;
        color(white, 0.49);
        line(mx, y+3, mx, y-h-10, 1.16);
        glow(mx, my, 17, f.tint, 0.83);
        color(white);
        disk(mx, my, 5.1);
        color(0x51557c);
        line(x, 188, x+w, 188, 2.3);
        color(white, 0.72);
        for (int k = 0; k < 2; ++k) line(x+w*k, 181, x+w*k, 195, 1.65);
        color(f.tint, 0.78);
        line(x, 188, pos, 188, 2.3);
        sphere(pos, 188, 10.6, f.tint);
        cairo_restore(c);
    }

public:
    Panel() {
        cairo_scale(c, 2, 2);
        cairo_set_line_cap(c, CAIRO_LINE_CAP_ROUND);
        cairo_set_line_join(c, CAIRO_LINE_JOIN_ROUND);
    }
    Panel(const Panel&) = delete;
    Panel& operator=(const Panel&) = delete;
    ~Panel() {
        cairo_destroy(c);
        cairo_surface_destroy(surface);
    }

    bool draw(int frame) {
        // Five lead-in frames, 50 frames of travel and a final hold.
        double time = clamp((frame - 5.) / 50., 0., 1.);
        color(0x09091c);
        cairo_paint(c);
        glow(783, 0, 480, 0x4931ab, 0.45, 0.54);
        glow(67, height, 500, 0x193a8a, 0.38, 0.55);
        label(31, 31, "COMMON MOTION", 13, 2.65, 0xbaafff);
        gradient(32, 74, 472, 74, white, 0xc5d4ff, 0x8adfff);
        label(29, 78, "Easing curves", 40, -1.4);
        string caption = "2.00 S    /    SAME DISTANCE";
        label(921-caption.size()*10.3, 63, caption, 16, 0.68, 0xdedcff);
        color(0x353864);
        line(24, 93, 936, 93, 2);
        gradient(24, 93, 936, 93, 0x54e8ff, 0x996bff, 0xf099ff);
        line(24, 93, 24+912*time, 93, 2.2);
        for (int i = 0; i < 8; ++i) plot(i, time);
        cairo_surface_flush(surface);
        if (cairo_status(c)) return false;

        // Reduce the 2x supersampled surface to packed RGB scanlines.
        array<unsigned char, width*3> row;
        for (int y = 0; y < height; ++y) {
            for (int x = 0; x < width; ++x) {
                auto top = pixels.data() + 4*y*width + 2*x;
                auto bottom = top + 2*width;
                for (int k = 0; k < 3; ++k) {
                    auto channel = [k](uint32_t argb) { return (argb >> (16-8*k)) & 255u; };
                    row[3*x+k] = (channel(top[0]) + channel(top[1]) +
                                  channel(bottom[0]) + channel(bottom[1]) + 2) / 4;
                }
            }
            cout.write(reinterpret_cast<const char*>(row.data()), row.size());
        }
        return cout.good();
    }
};

int main() {
    ios::sync_with_stdio(false);
    for (int i = 0; i < 70; ++i) {
        Panel panel;
        if (!panel.draw(i)) {
            cerr << "Could not render frame " << i << '\n';
            return 1;
        }
    }
    return 0;
}
