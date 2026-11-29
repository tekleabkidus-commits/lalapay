<?php

declare(strict_types=1);

use Illuminate\Database\Migrations\Migration;
use Illuminate\Support\Facades\DB;

return new class extends Migration
{
    public $withinTransaction = true;

    public function up(): void
    {
        $sql = file_get_contents(__DIR__ . '/sql/2026_09_09_000001_expand_example.sql');
        if ($sql === false) {
            throw new RuntimeException('Missing immutable migration SQL companion.');
        }
        if (!DB::unprepared($sql)) {
            throw new RuntimeException('Migration SQL execution failed.');
        }
    }

    public function down(): void
    {
        throw new LogicException('Forward-only migration; recover with a new reviewed migration.');
    }
};
