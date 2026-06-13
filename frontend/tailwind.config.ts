import type { Config } from "tailwindcss";

export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        // Sieve palette (matches design system)
        brand: {
          DEFAULT: "#534AB7",
          light: "#EEEDFE",
          dark: "#3C3489",
        },
        success: "#0F6E56",
        warning: "#BA7517",
        danger: "#A32D2D",
      },
    },
  },
  plugins: [],
} satisfies Config;
