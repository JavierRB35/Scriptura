package com.scriptura.app;

/** A short, stationary, single-pointer tap; independent of Android UI for regression tests. */
final class ReaderTapGesture {
    private final float slopSquared;
    private final long maximumDuration;
    private float x,y;
    private long started;
    private boolean eligible;

    ReaderTapGesture(float slop,long maximumDuration){
        this.slopSquared=slop*slop;
        this.maximumDuration=maximumDuration;
    }
    void begin(float x,float y,long time,boolean selectionActive){
        this.x=x;this.y=y;started=time;eligible=!selectionActive;
    }
    void move(float x,float y){
        float dx=x-this.x,dy=y-this.y;
        if(dx*dx+dy*dy>slopSquared)cancel();
    }
    void cancel(){eligible=false;}
    boolean finish(float x,float y,long time,boolean selectionActive){
        move(x,y);
        boolean result=eligible&&!selectionActive&&time>=started&&time-started<=maximumDuration;
        cancel();
        return result;
    }
}
