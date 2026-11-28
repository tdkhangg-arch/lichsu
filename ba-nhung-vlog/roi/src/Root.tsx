import React from "react";
import { Composition } from "remotion";
import { DemoNhanVat, FPS, TOTAL } from "./DemoNhanVat";

export const Root: React.FC = () => (
  <Composition id="BaNhung-ConRoi-Demo" component={DemoNhanVat} durationInFrames={TOTAL} fps={FPS} width={1920} height={1080} />
);
