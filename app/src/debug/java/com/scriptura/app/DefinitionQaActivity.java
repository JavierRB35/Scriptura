package com.scriptura.app;

import android.app.Activity;
import android.content.Intent;
import android.graphics.Color;
import android.os.Bundle;
import android.view.Gravity;
import android.widget.LinearLayout;
import android.widget.TextView;

/** Únicamente en debug. Prueba de selección sin EPUB protegido. No se distribuye en la APK release. */
public final class DefinitionQaActivity extends Activity {
    private TextView destination;
    private int dp(float n){return (int)(getResources().getDisplayMetrics().density*n+.5f);}
    @Override public void onCreate(Bundle savedInstanceState){
        super.onCreate(savedInstanceState);
        if(getIntent().getBooleanExtra("automatic-test",false)){automaticFixture();return;}
        LinearLayout root=new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setBackgroundColor(Color.rgb(255,252,246));
        root.setPadding(dp(20),dp(45),dp(20),dp(10));
        TextView heading=new TextView(this);heading.setText("LECTOR DE PRUEBA · SOLO DEBUG");
        heading.setTextSize(14);root.addView(heading);
        TextView word=new TextView(this);
        word.setText("Fariseos");
        word.setTextSize(30);word.setTextColor(Color.rgb(13,35,56));
        // Únicamente en la Activity de QA: desactivar sugerencias dinámicas
        // de Translate/Smart Text para que la barra tenga posiciones estables.
        // La aplicación real conserva el clasificador normal de Android.
        word.setTextClassifier(android.view.textclassifier.TextClassifier.NO_OP);
        word.setPadding(dp(8),dp(32),dp(8),dp(32));
        word.setGravity(Gravity.CENTER);
        root.addView(word,new LinearLayout.LayoutParams(-1,dp(160)));
        destination=new TextView(this);
        destination.setText("DESTINO: SIN ABRIR");
        destination.setTextSize(12);
        destination.setContentDescription("DESTINO: SIN ABRIR");
        root.addView(destination);
        setContentView(root);
        android.content.ClipboardManager clipboard=
            (android.content.ClipboardManager)getSystemService(CLIPBOARD_SERVICE);
        clipboard.addPrimaryClipChangedListener(()->{
            android.content.ClipData clip=clipboard.getPrimaryClip();
            if(clip!=null&&clip.getItemCount()>0&&clip.getItemAt(0).getText()!=null){
                String copied=clip.getItemAt(0).getText().toString();
                String result="COPIADO: "+copied;
                destination.setText(result);
                destination.setContentDescription(result);
            }
        });
        DefinitionUi.attach(this,word,false,new DefinitionUi.Delegate(){
            @Override public void openExternal(String url){
                // La misma acción que en MainActivity; interceptada para verificar
                // el Intent exacto sin depender de un navegador en el emulador.
                Intent intent=new Intent(Intent.ACTION_VIEW,android.net.Uri.parse(url));
                DefinitionQaActivity.this.startActivity(intent);
            }
            @Override public void explainWithGemini(String word){}
            @Override public void showError(String message){
                destination.setText("ERROR: "+message);
            }
        });
    }
    // Deterministic panel rendering and stale-result race; not part of release.
    private void automaticFixture(){
        LinearLayout root=new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setPadding(dp(20),dp(45),dp(20),dp(10));
        setContentView(root);
        java.util.concurrent.CountDownLatch release=new java.util.concurrent.CountDownLatch(1);
        java.util.concurrent.atomic.AtomicBoolean started=new java.util.concurrent.atomic.AtomicBoolean();
        AutomaticDictionary dictionary=new AutomaticDictionary(this,word->{
            if(word.equals("ávido")){
                started.set(true);
                long until=android.os.SystemClock.elapsedRealtime()+30000;
                while(android.os.SystemClock.elapsedRealtime()<until){
                    try{if(release.await(100,java.util.concurrent.TimeUnit.MILLISECONDS))break;}
                    catch(InterruptedException ignored){}
                }
                return new DictionaryLookup.Entry("RESPUESTA TARDÍA","https://es.wiktionary.org/wiki/%C3%A1vido");
            }
            return new DictionaryLookup.Entry("Que tiende a reñir.","https://es.wiktionary.org/wiki/rijoso");
        });
        android.widget.Button immediate=new android.widget.Button(this);
        immediate.setText("Consulta controlada");
        immediate.setOnClickListener(v->dictionary.update("rijoso"));
        root.addView(immediate);
        android.widget.Button slow=new android.widget.Button(this);
        slow.setText("Consulta lenta");
        slow.setOnClickListener(v->dictionary.update("ávido"));
        root.addView(slow);
        android.widget.Button multi=new android.widget.Button(this);
        multi.setText("Varias palabras");
        multi.setOnClickListener(v->{
            dictionary.update("dos palabras");
            release.countDown();
            multi.setText(started.get()?"CANCELACIÓN ACREDITADA":"CANCELACIÓN ANTES DE CONSULTA");
        });
        root.addView(multi);
    }
    @Override public void onBackPressed(){
        if(!AutomaticDictionary.dismissActive(this))super.onBackPressed();
    }
    @Override public void startActivity(Intent intent){
        if(intent.getAction()!=null&&intent.getAction().equals(Intent.ACTION_VIEW)
                &&intent.getData()!=null){
            String value="DESTINO: "+intent.getDataString();
            destination.setText(value);
            destination.setContentDescription(value);
            return;
        }
        super.startActivity(intent);
    }
}
