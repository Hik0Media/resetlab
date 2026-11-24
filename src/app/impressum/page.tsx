import type { Metadata } from "next";
import RechtstextSeite from "@/components/RechtstextSeite";

export const metadata: Metadata = { title: "Impressum – RESET LAB" };

export default function Impressum() {
  return <RechtstextSeite name="impressum" />;
}
