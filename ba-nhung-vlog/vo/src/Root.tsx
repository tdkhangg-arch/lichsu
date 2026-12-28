import React from "react";
import { Composition } from "remotion";
import { DemoVo, FPS, TOTAL } from "./DemoVo";
export const Root: React.FC = () => (
  <Composition id="BaNhung-Vo-Demo" component={DemoVo} durationInFrames={TOTAL} fps={FPS} width={1920} height={1080} />
);
