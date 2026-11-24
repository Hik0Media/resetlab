import type { Metadata } from "next";
import RechtstextSeite from "@/components/RechtstextSeite";

export const metadata: Metadata = { title: "Datenschutzerklärung – RESET LAB" };

export default function Datenschutz() {
  return <RechtstextSeite name="datenschutz" />;
}
